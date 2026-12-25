package fr.tousprets.app

import android.Manifest
import android.annotation.SuppressLint
import android.content.ActivityNotFoundException
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Bundle
import android.graphics.Bitmap
import android.print.PrintAttributes
import android.print.PrintManager
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import android.util.Base64
import android.view.ViewGroup
import android.view.WindowManager
import android.webkit.GeolocationPermissions
import android.webkit.JavascriptInterface
import android.webkit.PermissionRequest
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebView
import android.widget.FrameLayout
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.core.content.ContextCompat
import androidx.core.content.FileProvider
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.webkit.WebViewAssetLoader
import androidx.webkit.WebViewClientCompat
import androidx.webkit.WebViewCompat
import androidx.webkit.WebViewFeature
import java.io.File
import java.io.IOException
import java.util.Locale

/**
 * Tous prêts — appli Android native.
 * Le site est embarqué dans l'APK (assets/site) et servi en https local via
 * WebViewAssetLoader : l'appli fonctionne entièrement hors ligne, sans serveur.
 */
class MainActivity : ComponentActivity() {

    private companion object {
        const val LOCAL_HOST = WebViewAssetLoader.DEFAULT_DOMAIN // appassets.androidplatform.net
        const val SITE_ROOT = "https://$LOCAL_HOST/assets/site/"
        const val START_URL = SITE_ROOT + "index.html"
        const val PUBLIC_HOST = "tousprets.fr"

        // Ponts JS : partage, impression, fichiers, écran allumé et lecture vocale (non gérés par WebView)
        const val BRIDGE_JS = """
(function(){
  if (window.__tpBridge || !window.TPAndroid) return; window.__tpBridge = true;
  var blobs = {};
  var origCreate = URL.createObjectURL.bind(URL);
  URL.createObjectURL = function(o){ var u = origCreate(o); if (o instanceof Blob) blobs[u] = o; return u; };
  var origClick = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function(){
    var href = this.getAttribute('href') || '', name = this.getAttribute('download') || 'tous-prets.json';
    if (this.hasAttribute('download') && href.indexOf('blob:') === 0 && blobs[href]) {
      var b = blobs[href];
      var lecteur = new FileReader(); // Blob.text() manque aux WebView d'avant 2019
      lecteur.onload = function(){ TPAndroid.saveFile(name, b.type || 'application/octet-stream', String(lecteur.result)); };
      lecteur.readAsText(b);
      return;
    }
    if (this.hasAttribute('download') && href.indexOf('data:image/png;base64,') === 0) {
      TPAndroid.saveImage(name, href.slice(href.indexOf(',') + 1));
      return;
    }
    return origClick.call(this);
  };
  // Liens de téléchargement du site (PDF) : WebView ne sait ni les afficher ni les enregistrer
  document.addEventListener('click', function(e){
    var a = e.target && e.target.closest && e.target.closest('a[download][href]');
    if (a && a.href.indexOf(location.origin + '/') === 0) { e.preventDefault(); TPAndroid.openFile(a.href); }
  }, true);
  try {
    Object.defineProperty(navigator, 'share', { configurable: true, value: function(d){
      d = d || {};
      TPAndroid.share(d.title || '', d.text || '', d.url || '');
      return Promise.resolve();
    }});
  } catch(e) {}
  // Écran allumé pendant le métronome, le signal SOS et la lampe
  try {
    Object.defineProperty(navigator, 'wakeLock', { configurable: true, value: { request: function(){
      TPAndroid.keepAwake(true);
      return Promise.resolve({ release: function(){ TPAndroid.keepAwake(false); return Promise.resolve(); } });
    }}});
  } catch(e) {}
  // Lecture vocale : absente de WebView, confiée à la voix d'Android
  if (!('speechSynthesis' in window)) {
    var lus = {}, num = 0;
    window.SpeechSynthesisUtterance = function(t){ this.text = String(t || ''); this.lang = 'fr-FR'; this.rate = 1; };
    window.speechSynthesis = {
      getVoices: function(){ return []; },
      speak: function(u){ var id = 'u' + (++num); lus[id] = u; TPAndroid.speak(id, u.text, Number(u.rate) || 1); },
      cancel: function(){ lus = {}; TPAndroid.stopSpeaking(); }
    };
    window.__tpLu = function(id){ var u = lus[id]; delete lus[id]; if (u && u.onend) u.onend({}); };
    window.__tpMuet = function(){ var l = lus; lus = {}; Object.keys(l).forEach(function(k){ if (l[k].onend) l[k].onend({}); }); };
  }
  window.print = function(){ TPAndroid.print(document.title || 'Tous prets'); };
})();
"""
    }

    private lateinit var webView: WebView
    private var pendingPermission: PermissionRequest? = null
    private var pendingContent: ByteArray? = null

    private val cameraPermission =
        registerForActivityResult(ActivityResultContracts.RequestPermission()) { granted ->
            val req = pendingPermission ?: return@registerForActivityResult
            pendingPermission = null
            if (granted) {
                req.grant(arrayOf(PermissionRequest.RESOURCE_VIDEO_CAPTURE))
            } else {
                req.deny()
                toast(getString(R.string.camera_denied))
            }
        }

    private var pendingGeo: GeolocationPermissions.Callback? = null
    private var pendingGeoOrigin: String? = null

    private val locationPermission =
        registerForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { r ->
            pendingGeo?.invoke(pendingGeoOrigin, r.values.any { it }, false)
            pendingGeo = null; pendingGeoOrigin = null
        }

    private val createJson =
        registerForActivityResult(ActivityResultContracts.CreateDocument("application/json")) { enregistrer(it) }
    private val createImage =
        registerForActivityResult(ActivityResultContracts.CreateDocument("image/png")) { enregistrer(it) }

    private fun enregistrer(uri: Uri?) {
        val content = pendingContent
        pendingContent = null
        if (uri == null || content == null) return
        try {
            contentResolver.openOutputStream(uri)?.use { it.write(content) }
                ?: throw IllegalStateException("flux nul")
            toast(getString(R.string.saved))
        } catch (e: Exception) {
            toast(getString(R.string.save_failed))
        }
    }

    // Lecture vocale : moteur démarré au premier besoin
    private var voix: TextToSpeech? = null
    private var voixPrete = false
    private val aLire = ArrayDeque<Triple<String, String, Float>>()

    private fun lire(id: String, texte: String, vitesse: Float) {
        aLire.addLast(Triple(id, texte, vitesse))
        if (voixPrete) viderFile()
        // post : la réponse peut arriver avant la fin du constructeur
        else if (voix == null) voix = TextToSpeech(applicationContext) { etat -> webView.post { voixDemarree(etat) } }
    }

    private fun voixDemarree(etat: Int) {
        val v = voix ?: return
        val langue = if (etat == TextToSpeech.SUCCESS) v.setLanguage(Locale.FRANCE) else TextToSpeech.LANG_NOT_SUPPORTED
        if (langue < TextToSpeech.LANG_AVAILABLE) {
            voix = null
            v.shutdown()
            aLire.clear()
            toast(getString(R.string.no_voice))
            webView.evaluateJavascript("window.__tpMuet&&__tpMuet()", null)
            return
        }
        v.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
            override fun onStart(utteranceId: String?) {}
            override fun onDone(utteranceId: String?) = lu(utteranceId)
            @Deprecated("Deprecated in Java")
            override fun onError(utteranceId: String?) = lu(utteranceId)
        })
        voixPrete = true
        viderFile()
    }

    private fun viderFile() {
        val v = voix ?: return
        while (aLire.isNotEmpty()) {
            val (id, texte, vitesse) = aLire.removeFirst()
            v.setSpeechRate(vitesse)
            val r = v.speak(texte.take(TextToSpeech.getMaxSpeechInputLength()), TextToSpeech.QUEUE_ADD, null, id)
            if (r != TextToSpeech.SUCCESS) lu(id)
        }
    }

    private fun lu(id: String?) {
        val sur = id.orEmpty().filter { it.isLetterOrDigit() }
        runOnUiThread { webView.evaluateJavascript("window.__tpLu&&__tpLu('$sur')", null) }
    }

    private fun ecranAllume(oui: Boolean) {
        if (oui) window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        else window.clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
    }

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)

        val root = FrameLayout(this)
        webView = WebView(this)
        root.addView(
            webView,
            FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
        )
        setContentView(root)

        // Contenu sous les barres système (edge-to-edge obligatoire en targetSdk 35+)
        ViewCompat.setOnApplyWindowInsetsListener(root) { v, insets ->
            val bars = insets.getInsets(WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.ime())
            v.setPadding(bars.left, bars.top, bars.right, bars.bottom)
            WindowInsetsCompat.CONSUMED
        }

        val assetLoader = WebViewAssetLoader.Builder()
            .addPathHandler("/assets/", WebViewAssetLoader.AssetsPathHandler(this))
            .build()

        webView.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true          // localStorage : checklists, stock, voisins
            allowFileAccess = false
            allowContentAccess = false
            mediaPlaybackRequiresUserGesture = false // flux caméra du scan QR
            setSupportMultipleWindows(false)
            setSupportZoom(true)              // agrandir avec deux doigts, sans les boutons + et -
            builtInZoomControls = true
            displayZoomControls = false
        }
        webView.addJavascriptInterface(Bridge(), "TPAndroid")
        // Pont posé avant les scripts de la page ; sinon, à la fin du chargement (onPageFinished)
        if (WebViewFeature.isFeatureSupported(WebViewFeature.DOCUMENT_START_SCRIPT)) {
            WebViewCompat.addDocumentStartJavaScript(webView, BRIDGE_JS, setOf("https://$LOCAL_HOST"))
        }
        webView.setDownloadListener { url, _, _, _, _ ->
            if (url.startsWith("http")) handleUrl(Uri.parse(url))
        }

        webView.webViewClient = object : WebViewClientCompat() {
            override fun shouldInterceptRequest(view: WebView, request: WebResourceRequest): WebResourceResponse? =
                assetLoader.shouldInterceptRequest(request.url)

            override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean =
                handleUrl(request.url)

            override fun onPageStarted(view: WebView, url: String?, favicon: Bitmap?) = ecranAllume(false)

            override fun onPageFinished(view: WebView, url: String?) {
                view.evaluateJavascript(BRIDGE_JS, null)
            }
        }

        webView.webChromeClient = object : WebChromeClient() {
            override fun onGeolocationPermissionsShowPrompt(origin: String, callback: GeolocationPermissions.Callback) {
                if (Uri.parse(origin).host != LOCAL_HOST) { callback.invoke(origin, false, false); return }
                val ok = listOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION)
                    .any { ContextCompat.checkSelfPermission(this@MainActivity, it) == PackageManager.PERMISSION_GRANTED }
                if (ok) { callback.invoke(origin, true, false); return }
                pendingGeo?.invoke(pendingGeoOrigin, false, false)
                pendingGeo = callback; pendingGeoOrigin = origin
                locationPermission.launch(arrayOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION))
            }

            override fun onPermissionRequest(request: PermissionRequest) {
                runOnUiThread {
                    val wantsCamera = request.resources.contains(PermissionRequest.RESOURCE_VIDEO_CAPTURE)
                    if (!wantsCamera || request.origin.host != LOCAL_HOST) {
                        request.deny(); return@runOnUiThread
                    }
                    if (ContextCompat.checkSelfPermission(this@MainActivity, Manifest.permission.CAMERA)
                        == PackageManager.PERMISSION_GRANTED
                    ) {
                        request.grant(arrayOf(PermissionRequest.RESOURCE_VIDEO_CAPTURE))
                    } else {
                        pendingPermission?.deny()
                        pendingPermission = request
                        cameraPermission.launch(Manifest.permission.CAMERA)
                    }
                }
            }
        }

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (webView.canGoBack()) webView.goBack() else finish()
            }
        })

        if (savedInstanceState == null || webView.restoreState(savedInstanceState) == null) {
            webView.loadUrl(START_URL)
        }
    }

    /** Fichier présent dans la copie embarquée du site ? */
    private fun embarque(chemin: String): Boolean = try {
        assets.open("site/$chemin").close()
        true
    } catch (e: IOException) {
        false
    }

    /** Copie le PDF embarqué puis l'ouvre dans le lecteur du téléphone : fonctionne sans réseau. */
    private fun ouvrirPdf(chemin: String): Boolean {
        try {
            val f = File(File(cacheDir, "pdf").apply { mkdirs() }, chemin.substringAfterLast('/'))
            assets.open("site/$chemin").use { source -> f.outputStream().use { source.copyTo(it) } }
            val uri = FileProvider.getUriForFile(this, "$packageName.fichiers", f)
            startActivity(
                Intent(Intent.ACTION_VIEW).setDataAndType(uri, "application/pdf")
                    .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
            )
        } catch (e: ActivityNotFoundException) {
            toast(getString(R.string.no_pdf))
        } catch (e: IOException) {
            toast(getString(R.string.no_pdf))
        }
        return true
    }

    /** true = l'appli gère elle-même l'URL (hors WebView). */
    private fun handleUrl(uri: Uri): Boolean {
        val scheme = uri.scheme?.lowercase()
        val host = uri.host?.lowercase()
        val web = scheme == "https" || scheme == "http"
        return when {
            web && (host == LOCAL_HOST || host == PUBLIC_HOST || host == "www.$PUBLIC_HOST") -> {
                // « ./ » (logo, fil d'Ariane, Ma préparation) : un dossier n'existe pas dans les assets, on vise index.html
                val dossier = uri.path.orEmpty().let { it.isEmpty() || it.endsWith("/") }
                val chemin = uri.path.orEmpty().removePrefix("/assets/site").trimStart('/') + if (dossier) "index.html" else ""
                when {
                    // Page ou fichier absent de l'appli (publié depuis, flux RSS) : version en ligne, dans le navigateur
                    !embarque(chemin) ->
                        launch(Intent(Intent.ACTION_VIEW, Uri.parse("https://$PUBLIC_HOST/" + Uri.encode(chemin, "/"))))
                    chemin.endsWith(".pdf", ignoreCase = true) -> ouvrirPdf(chemin)
                    host == LOCAL_HOST && !dossier -> false
                    else -> {
                        // Accueil ou lien absolu vers le site : on ouvre la copie embarquée
                        val query = uri.encodedQuery?.let { "?$it" }.orEmpty()
                        val fragment = uri.encodedFragment?.let { "#$it" }.orEmpty()
                        webView.loadUrl(SITE_ROOT + chemin + query + fragment)
                        true
                    }
                }
            }
            scheme == "tel" -> launch(Intent(Intent.ACTION_DIAL, uri))
            scheme == "sms" || scheme == "smsto" || scheme == "mailto" -> launch(Intent(Intent.ACTION_SENDTO, uri))
            else -> launch(Intent(Intent.ACTION_VIEW, uri)) // sites externes : navigateur
        }
    }

    private fun launch(intent: Intent): Boolean {
        try {
            startActivity(intent)
        } catch (e: ActivityNotFoundException) {
            toast(getString(R.string.no_app))
        }
        return true
    }

    private fun toast(msg: String) = Toast.makeText(this, msg, Toast.LENGTH_SHORT).show()

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        webView.saveState(outState)
    }

    override fun onDestroy() {
        pendingPermission?.deny()
        voix?.shutdown()
        webView.destroy()
        super.onDestroy()
    }

    /** Appelé depuis le JS de la page (thread binder → retour sur le thread UI). */
    private inner class Bridge {
        @JavascriptInterface
        fun share(title: String, text: String, url: String) = runOnUiThread {
            val body = listOf(text, url).filter { it.isNotBlank() }.joinToString("\n")
            val send = Intent(Intent.ACTION_SEND).apply {
                type = "text/plain"
                putExtra(Intent.EXTRA_TEXT, body)
                if (title.isNotBlank()) putExtra(Intent.EXTRA_SUBJECT, title)
            }
            launch(Intent.createChooser(send, getString(R.string.share_title)))
        }

        @JavascriptInterface
        fun print(title: String) = runOnUiThread {
            val pm = getSystemService(PRINT_SERVICE) as PrintManager
            val name = title.ifBlank { "Tous prêts" }
            pm.print(name, webView.createPrintDocumentAdapter(name), PrintAttributes.Builder().build())
        }

        @JavascriptInterface
        fun saveFile(name: String, mime: String, content: String) = runOnUiThread {
            choisirFichier(content.toByteArray(Charsets.UTF_8)) { createJson.launch(name.ifBlank { "tous-prets-sauvegarde.json" }) }
        }

        @JavascriptInterface
        fun saveImage(name: String, base64: String) = runOnUiThread {
            val octets = try { Base64.decode(base64, Base64.DEFAULT) } catch (e: IllegalArgumentException) { null }
            if (octets == null) toast(getString(R.string.save_failed))
            else choisirFichier(octets) { createImage.launch(name.ifBlank { "tous-prets.png" }) }
        }

        private fun choisirFichier(contenu: ByteArray, ouvrir: () -> Unit) {
            pendingContent = contenu
            try {
                ouvrir()
            } catch (e: ActivityNotFoundException) {
                pendingContent = null
                toast(getString(R.string.save_failed))
            }
        }

        @JavascriptInterface
        fun openFile(url: String) = runOnUiThread {
            val uri = Uri.parse(url)
            if (!handleUrl(uri)) webView.loadUrl(url)
        }

        @JavascriptInterface
        fun keepAwake(on: Boolean) = runOnUiThread { ecranAllume(on) }

        @JavascriptInterface
        fun speak(id: String, text: String, rate: Float) = runOnUiThread { lire(id, text, rate.coerceIn(0.5f, 2f)) }

        @JavascriptInterface
        fun stopSpeaking() = runOnUiThread {
            aLire.clear()
            voix?.stop()
        }
    }
}
