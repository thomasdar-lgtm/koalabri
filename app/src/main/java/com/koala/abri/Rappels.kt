package com.koala.abri

import android.Manifest
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.Worker
import androidx.work.WorkerParameters
import org.json.JSONObject
import java.time.LocalDate
import java.time.temporal.ChronoUnit
import java.util.concurrent.TimeUnit

/** Rappels : 30 jours puis 7 jours avant une date, et tout le kit deux fois par an. */
object Rappels {
    private fun prefs(c: Context) = c.getSharedPreferences("rappels", Context.MODE_PRIVATE)

    fun garder(c: Context, s: String) = prefs(c).edit().putString("l", s).apply()

    fun programmer(c: Context) {
        c.getSystemService(NotificationManager::class.java)
            .createNotificationChannel(NotificationChannel("kit", "Péremption et contrôle du kit", NotificationManager.IMPORTANCE_DEFAULT))
        WorkManager.getInstance(c).enqueueUniquePeriodicWork(
            "kit", ExistingPeriodicWorkPolicy.KEEP, PeriodicWorkRequestBuilder<Controle>(24, TimeUnit.HOURS).setInitialDelay(12, TimeUnit.HOURS).build(),
        )
    }

    fun verifier(c: Context) {
        if (Build.VERSION.SDK_INT >= 33 && c.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) return
        val p = prefs(c)
        val o = JSONObject(p.getString("l", null) ?: return)
        val faits = p.getStringSet("faits", emptySet())!!
        val neufs = mutableSetOf<String>()
        val encore = mutableSetOf<String>()
        val noms = linkedSetOf<String>()
        val l = o.getJSONArray("l")
        for (i in 0 until l.length()) {
            val x = l.getJSONObject(i)
            val d = runCatching { LocalDate.parse(x.getString("d")) }.getOrNull() ?: continue
            val j = ChronoUnit.DAYS.between(LocalDate.now(), d)
            val palier = if (j <= 7) 7 else if (j <= 30) 30 else continue
            val cle = "${x.getString("n")}|$d|$palier"
            encore += cle
            if (cle !in faits) { neufs += cle; noms += x.getString("n") }
        }
        if (noms.isNotEmpty()) afficher(c, 1, if (noms.size == 1) "Un produit arrive à sa date" else "${noms.size} produits arrivent à leur date", noms.joinToString(", "))

        val revue = o.optLong("revue")
        val mois = 30L * 86_400_000
        val maintenant = System.currentTimeMillis()
        if (revue > 0 && maintenant - revue > 6 * mois && maintenant - p.getLong("revueDite", 0) > mois) {
            afficher(c, 2, "Vérifie ton kit d'urgence", "Dates, piles, batterie, vêtements : c'est l'heure du contrôle, deux fois par an.")
            p.edit().putLong("revueDite", maintenant).apply()
        }
        p.edit().putStringSet("faits", encore).apply()
    }

    private fun afficher(c: Context, id: Int, titre: String, texte: String) {
        val ouvrir = PendingIntent.getActivity(c, 0, Intent(c, MainActivity::class.java), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        c.getSystemService(NotificationManager::class.java).notify(
            id,
            NotificationCompat.Builder(c, "kit").setSmallIcon(R.drawable.ic_notif).setColor(0xFFFFD23F.toInt()).setContentTitle(titre).setContentText(texte)
                .setStyle(NotificationCompat.BigTextStyle().bigText(texte)).setAutoCancel(true).setContentIntent(ouvrir).build(),
        )
    }
}

class Controle(c: Context, p: WorkerParameters) : Worker(c, p) {
    override fun doWork(): Result {
        runCatching { Rappels.verifier(applicationContext) }
        return Result.success()
    }
}
