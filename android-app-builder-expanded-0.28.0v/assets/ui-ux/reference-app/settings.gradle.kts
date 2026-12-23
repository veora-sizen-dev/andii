pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}

// `projects.core.designsystem` instead of `project(":core:designsystem")`.
enableFeaturePreview("TYPESAFE_PROJECT_ACCESSORS")

rootProject.name = "Threadline"

include(":app")
include(":core:designsystem")
include(":core:model")
include(":core:data")
include(":core:ui")
include(":feature:inbox")
