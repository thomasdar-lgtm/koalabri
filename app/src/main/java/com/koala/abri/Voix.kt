package com.koala.abri

import android.content.Intent
import android.media.AudioAttributes
import android.media.AudioFocusRequest
import android.media.AudioManager
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import android.util.Log
import java.util.Locale

/** Lecture à voix haute avec la voix du téléphone, en ne gardant que les voix françaises qui marchent sans réseau. Tout se passe sur le fil principal. */
class Voix(private val a: MainActivity) {
    private var tts: TextToSpeech? = null
    private var prete = false
    private var attente: Pair<String, Int>? = null
    private val son = a.getSystemService(AudioManager::class.java)
    private val attributs = AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_MEDIA).setContentType(AudioAttributes.CONTENT_TYPE_SPEECH).build()
    // Appel entrant ou autre appli qui prend le son : on met en pause. La musique, elle, baisse seulement.
    private val focus = AudioFocusRequest.Builder(AudioManager.AUDIOFOCUS_GAIN_TRANSIENT_MAY_DUCK).setAudioAttributes(attributs)
        .setOnAudioFocusChangeListener { if (it == AudioManager.AUDIOFOCUS_LOSS || it == AudioManager.AUDIOFOCUS_LOSS_TRANSIENT) a.js("voixPause") }.build()

    fun dire(texte: String, id: Int) = a.runOnUiThread {
        if (tts != null && prete) { parler(texte, id); return@runOnUiThread }
        attente = texte to id
        if (tts != null) return@runOnUiThread
        var t: TextToSpeech? = null
        // Le retour peut arriver avant la fin du constructeur : on le remet dans la file
        t = TextToSpeech(a) { etat -> a.window.decorView.post { if (tts === t) demarree(etat == TextToSpeech.SUCCESS) } }
        tts = t
    }

    private fun demarree(ok: Boolean) {
        val t = tts ?: return
        val voix = if (ok) runCatching { choisir(t) }.getOrDefault(false) else false
        Log.i("Koalabri", "voix : moteur=$ok francais=$voix ${runCatching { t.voice?.name }.getOrNull()}")
        val d = attente; attente = null
        if (!voix) { liberer(); if (d != null) a.js("voixErreur", d.second, "absente"); return }
        t.setAudioAttributes(attributs)
        t.setSpeechRate(0.95f)
        t.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
            override fun onStart(u: String) = a.js("voixDebut", u.toInt())
            override fun onDone(u: String) = a.js("voixFinie", u.toInt())
            @Deprecated("Deprecated in Java") override fun onError(u: String) = a.js("voixErreur", u.toInt(), "panne")
            override fun onError(u: String, code: Int) = a.js("voixErreur", u.toInt(), "panne")
        })
        prete = true
        if (d != null) parler(d.first, d.second)
    }

    /** Garde la voix française réglée par défaut si elle est dans le téléphone, sinon prend la meilleure qui l'est. */
    private fun choisir(t: TextToSpeech): Boolean {
        val r = t.setLanguage(Locale.FRANCE)
        fun locale(v: android.speech.tts.Voice) = v.locale.language in listOf("fr", "fra") && !v.isNetworkConnectionRequired &&
            TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED !in (v.features ?: emptySet())
        t.voice?.let { if (locale(it)) return true }
        val l = t.voices?.filter(::locale).orEmpty()
        val v = l.maxByOrNull { it.quality + if (it.locale.country in listOf("FR", "FRA")) 1000 else 0 }
        if (v != null) return t.setVoice(v) == TextToSpeech.SUCCESS
        // Vieux moteur qui ne donne pas la liste de ses voix
        return t.voices.isNullOrEmpty() && r >= TextToSpeech.LANG_AVAILABLE
    }

    private fun parler(texte: String, id: Int) {
        son.requestAudioFocus(focus)
        Log.i("Koalabri", "voix : lit $id")
        if (tts?.speak(texte, TextToSpeech.QUEUE_FLUSH, null, id.toString()) != TextToSpeech.SUCCESS) { liberer(); a.js("voixErreur", id, "panne") }
    }

    fun taire() = a.runOnUiThread { attente = null; tts?.stop(); son.abandonAudioFocusRequest(focus) }

    fun muet() = son.getStreamVolume(AudioManager.STREAM_MUSIC) == 0

    fun installer() = a.runOnUiThread {
        runCatching { a.startActivity(Intent(TextToSpeech.Engine.ACTION_INSTALL_TTS_DATA)) }
            .recoverCatching { a.startActivity(Intent("com.android.settings.TTS_SETTINGS")) }
            .onFailure { a.js("toast", "Cherche « Synthèse vocale » dans les réglages du téléphone") }
    }

    fun liberer() { prete = false; attente = null; tts?.shutdown(); tts = null; son.abandonAudioFocusRequest(focus) }
}
