plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "fr.tousprets.app"
    compileSdk = 36

    defaultConfig {
        // Même nom de paquet que la fiche Play existante
        applicationId = "app.thesurvivaliste.prep"
        minSdk = 24
        targetSdk = 36
        versionCode = 6
        versionName = "2.1.0"
    }

    buildTypes {
        release {
            // Pas de signature ici : l'AAB est signé ensuite avec la clé d'importation
            // Bonne clé : certificat SHA-256 4C:36:D3:DC…75:F1:41 (paquet du 11/11/2026 fait pour app.thesurvivaliste.prep).
            // L'autre paquet du même jour (2C:FA:16:80…, com.thesurvivaliste.app) n'est pas la clé de cette appli.
            // R8 : retire le code et les ressources des bibliothèques dont l'appli ne se sert pas
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
        // Même code réduit que « release », mais ouvrable par l'essai automatique. Jamais publié.
        create("essai") {
            initWith(getByName("release"))
            isDebuggable = true
            signingConfig = signingConfigs.getByName("debug")
            matchingFallbacks += "release"
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.16.0")
    implementation("androidx.activity:activity-ktx:1.10.1")
    implementation("androidx.webkit:webkit:1.14.0")
}
