# Le pont est appelé par son nom depuis les pages (window.TPAndroid) : garder la classe et ses méthodes
-keepattributes RuntimeVisibleAnnotations
-keep class fr.tousprets.app.MainActivity$Bridge {
    @android.webkit.JavascriptInterface <methods>;
}
