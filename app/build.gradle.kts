plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.koala.abri"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.koala.abri"
        minSdk = 30
        targetSdk = 35
        versionCode = 10
        versionName = "1.7.0"
    }

    signingConfigs {
        create("release") {
            storeFile = file("koalabri.jks")
            storePassword = "koalabri"
            keyAlias = "koalabri"
            keyPassword = "koalabri"
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfig = signingConfigs.getByName("release")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
    buildFeatures { buildConfig = true }
}

dependencies {
    implementation("androidx.activity:activity-ktx:1.9.3")
    implementation("androidx.core:core-ktx:1.15.0")
    // Rappels de péremption, même appli fermée
    implementation("androidx.work:work-runtime-ktx:2.9.1")
}
