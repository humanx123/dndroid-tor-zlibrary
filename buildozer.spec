[app]
# Title of your application
title = Droid Tor ZLibrary

# Package name
package.name = droidtorzlib

# Package domain
package.domain = org.example

# Source code directory
source.dir = .

# Source files to include
source.include_exts = py,png,jpg,kv,atlas,json

# Application version
version = 1.0.0

# Application requirements
requirements = python3,kivy,requests,pysocks

# Supported orientations
orientation = portrait

# Android specific
fullscreen = 0

# Android permissions
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE

# Android API level
android.minapi = 21
android.api = 33
android.ndk_api = 21

# Build tools version
android.build_tools_version = 33.0.2

# Arch to build for
android.archs = arm64-v8a,armeabi-v7a

# Android entry point
android.entrypoint = org.kivy.android.PythonActivity

# Android presplash color
android.presplash_color = #1a1a1a

# Android logcat filters
android.logcat_filters = *:S python:D

# Allow backup
android.allow_backup = True

# Skip update of Android SDK
android.skip_update = False

# Accept SDK license
android.accept_sdk_license = True

# Gradle dependencies
android.gradle_dependencies =

# Enable AndroidX
android.enable_androidx = True

# SDK and NDK paths (auto-detected by buildozer on GitHub Actions)
# android.sdk_path =
# android.ndk_path =

[buildozer]
# Buildozer log level (0 = error, 1 = info, 2 = debug)
log_level = 2

# Display warning on stdout
warn_on_root = 1
