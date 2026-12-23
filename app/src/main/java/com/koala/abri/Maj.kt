package com.koala.abri

import android.content.Intent
import android.net.Uri
import android.provider.Settings
import androidx.core.content.FileProvider
import org.json.JSONObject
import java.io.File
import java.net.HttpURLConnection
import java.net.URL

/** Mise à jour depuis la dernière publication GitHub. Sans réseau, tout le reste de l'appli marche. */
object Maj {
    private const val API = "https://api.github.com/repos/thomasdar-lgtm/koalabri/releases/latest"
    @Volatile private var lien: String? = null
    @Volatile private var enCours = false

    fun plusRecente(a: String, b: String): Boolean {
        val x = a.split(".").map { it.toIntOrNull() ?: 0 }
        val y = b.split(".").map { it.toIntOrNull() ?: 0 }
        for (i in 0 until maxOf(x.size, y.size)) {
            val p = x.getOrElse(i) { 0 }
            val q = y.getOrElse(i) { 0 }
            if (p != q) return p > q
        }
        return false
    }

    private fun ouvrir(u: String) = (URL(u).openConnection() as HttpURLConnection).apply { connectTimeout = 8000; readTimeout = 20000 }

    fun chercher(a: MainActivity, main: Boolean) {
        Thread {
            try {
                val c = ouvrir(API)
                val o = JSONObject(c.inputStream.use { it.bufferedReader().readText() })
                val v = o.getString("tag_name").removePrefix("v")
                val l = o.getJSONArray("assets")
                val u = (0 until l.length()).map { l.getJSONObject(it) }.firstOrNull { it.getString("name").endsWith(".apk") }?.getString("browser_download_url")
                if (u != null && plusRecente(v, BuildConfig.VERSION_NAME)) { lien = u; a.js("majTrouvee", v, main) } else a.js("majTrouvee", null, main)
            } catch (e: Exception) {
                if (main) a.js("toast", "Pas de connexion, réessaie plus tard")
            }
        }.start()
    }

    fun installer(a: MainActivity) {
        val u = lien ?: return
        if (!a.packageManager.canRequestPackageInstalls()) {
            a.js("toast", "Autorise Koalabri à installer des applis, puis reviens appuyer sur Installer")
            a.runOnUiThread { a.startActivity(Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:${a.packageName}"))) }
            return
        }
        if (enCours) return
        enCours = true
        Thread {
            try {
                val f = File(File(a.cacheDir, "updates").apply { mkdirs() }, "Koalabri.apk")
                val c = ouvrir(u)
                val total = c.contentLengthLong
                var fait = 0L
                var vu = -1
                c.inputStream.use { e ->
                    f.outputStream().use { s ->
                        val t = ByteArray(65536)
                        while (true) {
                            val n = e.read(t)
                            if (n < 0) break
                            s.write(t, 0, n)
                            fait += n
                            val p = if (total > 0) (fait * 100 / total).toInt() else 0
                            if (p != vu) { vu = p; a.js("majProgres", p) }
                        }
                    }
                }
                val uri = FileProvider.getUriForFile(a, "${a.packageName}.files", f)
                a.runOnUiThread {
                    a.startActivity(Intent(Intent.ACTION_VIEW).setDataAndType(uri, "application/vnd.android.package-archive").addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION))
                }
            } catch (e: Exception) {
                a.js("toast", "Téléchargement impossible, vérifie ta connexion")
            } finally {
                enCours = false
            }
        }.start()
    }
}
