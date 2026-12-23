pluginManagement {
    repositories {
        google()
        // Miroir de Maven Central tenu par Google : évite les refus « Too Many Requests »
        maven("https://maven-central.storage-download.googleapis.com/maven2/")
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        // Miroir de Maven Central tenu par Google : évite les refus « Too Many Requests »
        maven("https://maven-central.storage-download.googleapis.com/maven2/")
        mavenCentral()
    }
}
rootProject.name = "TousPrets"
include(":app")
