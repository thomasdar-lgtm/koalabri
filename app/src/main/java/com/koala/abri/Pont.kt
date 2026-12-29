package com.koala.abri

import android.Manifest
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.hardware.camera2.CameraCharacteristics
import android.hardware.camera2.CameraManager
import android.location.Location
import android.location.LocationManager
import android.net.Uri
import android.os.Handler
import android.os.HandlerThread
import android.os.CancellationSignal
import android.os.VibrationEffect
import android.os.Vibrator
import android.util.AtomicFile
import android.view.WindowManager
import android.webkit.JavascriptInterface
import androidx.core.content.FileProvider
import java.io.File

/** Ce que l'interface peut demander au téléphone. */
class Pont(private val a: MainActivity) : SensorEventListener {
    private val fichier = AtomicFile(File(a.filesDir, "koalabri.json"))

    // ---------- Données ----------
    @JavascriptInterface fun lire(): String = synchronized(fichier) { runCatching { String(fichier.readFully(), Charsets.UTF_8) }.getOrDefault("") }

    @JavascriptInterface fun ecrire(s: String) = synchronized(fichier) {
        val f = fichier.startWrite()
        try { f.write(s.toByteArray()); fichier.finishWrite(f) } catch (e: Exception) { fichier.failWrite(f); a.js("toast", "Enregistrement impossible : mémoire pleine ?") }
    }

    @JavascriptInterface fun echeances(s: String) = Rappels.garder(a, s)
    @JavascriptInterface fun pret() = a.interfacePrete()
    @JavascriptInterface fun marge(): Float = a.margeHaut
    @JavascriptInterface fun version(): String = BuildConfig.VERSION_NAME

    // ---------- Appels et partages : rien ne part sans une confirmation dans l'appli ouverte ----------
    private fun lancer(i: Intent) = a.runOnUiThread { runCatching { a.startActivity(i) }.onFailure { a.js("toast", "Aucune appli pour faire ça") } }

    @JavascriptInterface fun appeler(n: String) = lancer(Intent(Intent.ACTION_DIAL, Uri.fromParts("tel", n, null)))
    @JavascriptInterface fun sms(n: String) = lancer(Intent(Intent.ACTION_SENDTO, Uri.fromParts("smsto", n, null)))
    @JavascriptInterface fun lien(u: String) { if (u.startsWith("https://")) lancer(Intent(Intent.ACTION_VIEW, Uri.parse(u))) }

    @JavascriptInterface fun partager(titre: String, texte: String) =
        lancer(Intent.createChooser(Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_SUBJECT, titre).putExtra(Intent.EXTRA_TEXT, texte), titre))

    @JavascriptInterface fun exporter(s: String) {
        val f = File(File(a.cacheDir, "share").apply { mkdirs() }, "Kit Koalabri.json")
        f.writeText(s)
        val uri = FileProvider.getUriForFile(a, "${a.packageName}.files", f)
        val i = Intent(Intent.ACTION_SEND).setType("application/json").putExtra(Intent.EXTRA_STREAM, uri).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
        i.clipData = android.content.ClipData.newRawUri("", uri)
        lancer(Intent.createChooser(i, "Envoyer le kit"))
    }

    @JavascriptInterface fun importer() = a.choisirFichier()
    @JavascriptInterface fun notifs() = a.demanderNotifs()

    // ---------- Lecture à voix haute ----------
    private val voix = Voix(a)
    @JavascriptInterface fun dire(texte: String, id: Int) = voix.dire(texte, id)
    @JavascriptInterface fun taire() = voix.taire()
    @JavascriptInterface fun muet(): Boolean = voix.muet()
    @JavascriptInterface fun voixInstaller() = voix.installer()

    // ---------- Écran, vibreur ----------
    @JavascriptInterface fun eveil(oui: Boolean) = a.runOnUiThread {
        if (oui) a.window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON) else a.window.clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
    }

    @JavascriptInterface fun vibre(ms: Int) {
        runCatching { a.getSystemService(Vibrator::class.java).vibrate(VibrationEffect.createOneShot(ms.coerceIn(1, 1000).toLong(), VibrationEffect.DEFAULT_AMPLITUDE)) }
    }

    // ---------- Lampe et SOS ----------
    private val cam = a.getSystemService(CameraManager::class.java)
    private val fil = HandlerThread("lampe").apply { start() }
    private val main = Handler(fil.looper)
    private val flash: String? by lazy { runCatching { cam.cameraIdList.firstOrNull { cam.getCameraCharacteristics(it).get(CameraCharacteristics.FLASH_INFO_AVAILABLE) == true } }.getOrNull() }
    private fun torche(oui: Boolean) = runCatching { cam.setTorchMode(flash!!, oui) }.isSuccess

    /** « on », « sos » ou vide pour éteindre. */
    @JavascriptInterface fun lampe(m: String) {
        main.removeCallbacksAndMessages(null)
        main.post {
            if (!torche(m == "on")) { a.js("etatLampe", ""); a.js("toast", "Lampe indisponible"); return@post }
            if (m == "sos") sos(0)
            a.js("etatLampe", m)
        }
    }

    // SOS en morse (allumé, éteint…) : point 200 ms, trait 600 ms, puis une pause
    private val morse = longArrayOf(200, 200, 200, 200, 200, 600, 600, 200, 600, 200, 600, 600, 200, 200, 200, 200, 200, 1800)
    private fun sos(i: Int) {
        torche(i % 2 == 0)
        main.postDelayed({ sos((i + 1) % morse.size) }, morse[i])
    }

    // ---------- Boussole ----------
    private val capteurs = a.getSystemService(SensorManager::class.java)
    private var dernier = 0L

    @JavascriptInterface fun boussole(oui: Boolean) {
        capteurs.unregisterListener(this)
        if (!oui) return
        val s = capteurs.getDefaultSensor(Sensor.TYPE_ROTATION_VECTOR)
        if (s == null) a.js("toast", "Pas de boussole sur ce téléphone") else capteurs.registerListener(this, s, SensorManager.SENSOR_DELAY_UI)
    }

    override fun onSensorChanged(e: SensorEvent) {
        if (e.timestamp - dernier < 80_000_000) return
        dernier = e.timestamp
        val m = FloatArray(9)
        SensorManager.getRotationMatrixFromVector(m, e.values)
        val o = SensorManager.getOrientation(m, FloatArray(3))
        val d = (Math.toDegrees(o[0].toDouble()) + 360) % 360
        if (d.isFinite()) a.js("cap", d)
    }

    override fun onAccuracyChanged(s: Sensor?, p: Int) {}

    // ---------- Position ----------
    private var annule: CancellationSignal? = null
    private fun permis(p: String) = a.checkSelfPermission(p) == PackageManager.PERMISSION_GRANTED

    @JavascriptInterface fun position() {
        if (permis(Manifest.permission.ACCESS_FINE_LOCATION)) chercher() else a.demanderLieu()
    }

    fun positionApresDemande() {
        if (permis(Manifest.permission.ACCESS_FINE_LOCATION) || permis(Manifest.permission.ACCESS_COARSE_LOCATION)) chercher()
        else a.js("position", null, "Autorise la position pour Koalabri dans les réglages du téléphone.", 0)
    }

    private fun chercher() = a.runOnUiThread {
        val g = a.getSystemService(LocationManager::class.java)
        val source = when {
            permis(Manifest.permission.ACCESS_FINE_LOCATION) && g.isProviderEnabled(LocationManager.GPS_PROVIDER) -> LocationManager.GPS_PROVIDER
            g.isProviderEnabled(LocationManager.NETWORK_PROVIDER) -> LocationManager.NETWORK_PROVIDER
            else -> { a.js("position", null, "Active la localisation du téléphone, puis réessaie.", 0); return@runOnUiThread }
        }
        annule?.cancel()
        val c = CancellationSignal().also { annule = it }
        try {
            g.getCurrentLocation(source, c, a.mainExecutor) { l: Location? ->
                if (l != null) a.js("position", l.latitude, l.longitude, l.accuracy)
                else a.js("position", null, "Aucun satellite trouvé. Va dehors, ciel dégagé, et réessaie.", 0)
            }
        } catch (e: SecurityException) {
            a.js("position", null, "Autorise la position pour Koalabri dans les réglages du téléphone.", 0)
        }
    }

    // ---------- Mise à jour ----------
    @JavascriptInterface fun chercherMaj(main: Boolean) = Maj.chercher(a, main)
    @JavascriptInterface fun installerMaj() = Maj.installer(a)

    fun fermer() {
        voix.liberer()
        capteurs.unregisterListener(this)
        annule?.cancel()
        main.removeCallbacksAndMessages(null)
        main.post { torche(false) }
        fil.quitSafely()
    }
}
