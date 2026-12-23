plugins {
    alias(libs.plugins.android.application) apply false
    alias(libs.plugins.android.library) apply false
    alias(libs.plugins.compose) apply false
    alias(libs.plugins.serialization) apply false
    alias(libs.plugins.roborazzi) apply false
}

// Robolectric normally downloads its android-all jar at test time. In offline CI images
// (and this sandbox) the jar is pre-installed; pass
//   -Probolectric.dependency.dir=/path/to/jars
// to run fully offline. Without the property the default download path is used.
subprojects {
    tasks.withType<Test>().configureEach {
        val robolectricDir = providers.gradleProperty("robolectric.dependency.dir").orNull
        if (!robolectricDir.isNullOrBlank()) {
            systemProperty("robolectric.offline", "true")
            systemProperty("robolectric.dependency.dir", robolectricDir)
        }
        maxHeapSize = "2g"
    }
}
