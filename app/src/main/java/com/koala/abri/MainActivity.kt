package com.koala.abri

import android.Manifest
import android.annotation.SuppressLint
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Color
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.view.ViewGroup
import android.webkit.RenderProcessGoneDetail
import android.webkit.WebResourceRequest
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.FrameLayout
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.result.contract.ActivityResultContracts
import androidx.core.view.ViewCompat
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import org.json.JSONObject

/** Une seule fenêtre : l'interface (assets/www) dans une WebView, sans aucun accès réseau, reliée au téléphone par [Pont]. */
class MainActivity : ComponentActivity() {
    lateinit var web: WebView
    private lateinit var pont: Pont
    private var prete = false
    @Volatile var margeHaut = 0f
    private var enAttente: String? = null

    private val choisir = registerForActivityResult(ActivityResultContracts.OpenDocument()) { it?.let(::recevoir) }
    private val demandeLieu = registerForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { pont.positionApresDemande() }
    private val demandeNotif = registerForActivityResult(ActivityResultContracts.RequestPermission()) { ok ->
        js("toast", if (ok) "Rappels activés" else "Rappels refusés : autorise les notifications dans les réglages du téléphone")
    }

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        WindowCompat.setDecorFitsSystemWindows(window, false)
        WindowCompat.getInsetsController(window, window.decorView).apply {
            isAppearanceLightStatusBars = false
            isAppearanceLightNavigationBars = false
        }
        pont = Pont(this)
        web = WebView(this).apply {
            setBackgroundColor(Color.parseColor("#00071A"))
            settings.javaScriptEnabled = true
            settings.blockNetworkLoads = true
            settings.allowContentAccess = false
            settings.mediaPlaybackRequiresUserGesture = false
            // Suit la taille de police du téléphone, sans casser la mise en page
            settings.textZoom = (resources.configuration.fontScale * 100).toInt().coerceIn(90, 120)
            overScrollMode = WebView.OVER_SCROLL_NEVER
            webViewClient = object : WebViewClient() {
                override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest) = true

                // Affichage arrêté par Android (mémoire, mise à jour de WebView) : on rouvre l'écran au lieu de fermer l'appli
                override fun onRenderProcessGone(view: WebView, detail: RenderProcessGoneDetail): Boolean {
                    recreate()
                    return true
                }
            }
            addJavascriptInterface(pont, "Pont")
        }
        val fond = FrameLayout(this).apply {
            setBackgroundColor(Color.parseColor("#06102B"))
            addView(web, ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
        }
        ViewCompat.setOnApplyWindowInsetsListener(fond) { v, ins ->
            val b = ins.getInsets(WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.displayCutout() or WindowInsetsCompat.Type.ime())
            (web.layoutParams as FrameLayout.LayoutParams).setMargins(b.left, 0, b.right, b.bottom)
            web.requestLayout()
            // Les illustrations passent sous la barre d'état ; l'interface décale ses textes d'autant
            margeHaut = b.top / resources.displayMetrics.density
            js("marge", margeHaut)
            WindowInsetsCompat.CONSUMED
        }
        setContentView(fond)
        volumeControlStream = android.media.AudioManager.STREAM_MUSIC

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                web.evaluateJavascript("window.retour ? window.retour() : false") { if (it != "true") moveTaskToBack(true) }
            }
        })
        web.loadUrl("file:///android_asset/www/index.html")
        Rappels.programmer(this)
        lireIntent(intent)
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        lireIntent(intent)
    }

    override fun onPause() {
        super.onPause()
        pont.boussole(false)
        // Écran éteint ou autre appli (un appel au 15, par exemple) : la lecture se met en pause
        pont.taire()
        js("voixPause")
    }

    override fun onDestroy() {
        pont.fermer()
        web.destroy()
        super.onDestroy()
    }

    /** Appelle une fonction de l'interface avec des textes, des nombres ou null. */
    fun js(fonction: String, vararg args: Any?) = runOnUiThread {
        val a = args.joinToString(",") { if (it is String) JSONObject.quote(it) else it.toString() }
        web.evaluateJavascript("window.$fonction && window.$fonction($a)", null)
    }

    fun interfacePrete() = runOnUiThread {
        prete = true
        enAttente?.let { js("recu", it) }
        enAttente = null
    }

    fun choisirFichier() = runOnUiThread { choisir.launch(arrayOf("application/json", "application/octet-stream", "text/plain")) }

    fun demanderLieu() = runOnUiThread {
        demandeLieu.launch(arrayOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION))
    }

    fun demanderNotifs() = runOnUiThread {
        if (Build.VERSION.SDK_INT < 33 || checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) == PackageManager.PERMISSION_GRANTED) js("toast", "Rappels déjà activés")
        else demandeNotif.launch(Manifest.permission.POST_NOTIFICATIONS)
    }

    private fun lireIntent(i: Intent?) {
        if (i?.action != Intent.ACTION_SEND) return
        val uri = if (Build.VERSION.SDK_INT >= 33) i.getParcelableExtra(Intent.EXTRA_STREAM, Uri::class.java)
        else @Suppress("DEPRECATION") i.getParcelableExtra<Uri>(Intent.EXTRA_STREAM)
        i.action = null
        uri?.let(::recevoir)
    }

    private fun recevoir(uri: Uri) {
        Thread {
            // Un kit pèse quelques Ko : au-delà de 1 Mo, ce n'est pas un fichier Koalabri
            val texte = runCatching {
                contentResolver.openInputStream(uri)!!.use { f ->
                    val o = java.io.ByteArrayOutputStream()
                    val t = ByteArray(16384)
                    while (o.size() <= 1_000_000) {
                        val n = f.read(t)
                        if (n < 0) break
                        o.write(t, 0, n)
                    }
                    if (o.size() > 1_000_000) "" else String(o.toByteArray(), Charsets.UTF_8)
                }
            }.getOrDefault("")
            runOnUiThread { if (prete) js("recu", texte) else enAttente = texte }
        }.start()
    }
}
