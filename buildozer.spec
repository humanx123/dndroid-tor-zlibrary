[app]
# (str) Title of your application
title = Droid Tor ZLibrary

# (str) Package name
package.name = dndroid.tor.zlibrary

# (str) Package domain (needed for android app name)
package.domain = org.example

# (str) Source one main python file (template replaced)
source.root = .

# (list) Source files to include (let autodetection find them)
source.include_exts = py,png,jpg,kv,atlas

# (list) List of inclusions using pattern matching
source.include_patterns = assets/**,**/*.kv,**/*.py

# (str) Presplash of the application
presplash.filename = data/presplash.png
presplash.color = 20/255, 20/255, 20/255, 255

# (str) Icon of the application
icon.filename = data/icon.png

# (str) Orientation
orientation = portrait

# (str) Log level (0 = debug, 1 = info, 2 = warning).
log_level = 1

# (int) Enforce to get the target sdk version
minsdk = 21

# (int) Target sdk version
targetsdk = 33

# (int) Minimum api to use
minapi = 21

# (str) Camera orientation
camera_orientation = portrait

# (bool) Whether to include VTK (experimental)
include_vtk = False

# (bool) Service (as windows service if enabled on windows)
enable_service = False

# (int) Install to option, choose what to install as default
install_to = prefix

# (list) List of binary instructions to run before the application starts
# preexec_strings = [ ]

# (list) List of environment variables to add to the environment
# env_files = [ ]

# (list)tlist File to source before running shell command
# import_functions = [ ]

# (str) Python path can be defined here
# pythonpath =

# (list) Whitelist packages to include by name
# whitelist_packages = sqlite3

# (list) List of packages to remove by name
# remove_packages = pythonocr

# (bool) Whether to enforce exact versions to source
# lock.enabled = false

# (str) ssl Certificate file path
# ssl_ cert =

# (bool) Use Kivy clock for schedule
# use_kivy_clock = True

# (bool) States if the system automatically cleaned the temp directory
auto_clean = False

# (list) Applications to add to whitelist
# whitelist_app = [ ]

# (list) Primary modules to include (required for Android)
# primary.modules = [ ]

# (list) necessary modules to include
# necessary.modules = [ ]

# (list) modules to exclude
# excluded_modules = [ ]

# (list) blacklist of modules to exclude from auto-detection
# blacklist_modules = [ ]

# (list) Whitelist of modules to add to list of modules to blacklist
# whitelist_blacklist_modules = [ ]

# (list) Whitelist packages by masks
# whitelist_packages_mask = [ ]

# (list) List of directories to search for libraries
# library.directories = [ ]

# (str) Work directory (relative to source.root)
# work.directory =

# (str) Source git commit hash (when it changes, source is rebuilt)
# source.git.commit =

# (bool) Whether to ship the source code in the APK
# source.include = False

# (bool) Update dataset
# update.dataset = False

# (list) Source patterns to whitelist
# source.patterns = [ ]

# (list) Source patterns to exclude
# source.exclude = [ ]

# (str) OpenSSL text
# openssl_text =

# (str) P4P path can be defined here
# p4p_path =

# (str) Obfuscator
# obfuscator =

# (list) apps to whitelist
# whitelist_kivy = [core, graphics, input]

# (str) Kivy version
kivy_version = 1.0.9

# (str) App entry point
appentrypoint = main.py

# (str) Unique identifier (MUST change if you plan to publish an update!)
# uid = org.example.dndroid.tor.zlibrary

# (str) Android platform to build against
# android.platform = 28

# (bool) Enable the record functionality, which dictates whether or not the
# built apk has the record flag set
# enable_record = False

# (list) Android reason. Make sure you understand the terms before enabling.
# android.reason =

# (bool) Filter Warnings (when editing warnings is not available, this
# filters them out)
# filter_warnings =

# (list) Plugins to add (add generally, require too)
# plugin =

# (list) Pre-configured plugins to add (by name)
plugins = dotenv, tkinter

# (list) Assembly inclusions
# assemblies = [ ]

# (str) Axolotl version (for encryption)
# axolotl.version =

# (str) NDK path
# ndk.dir =

# (str) Android SDK path
# sdk.dir =

# (str) Java JDK path
# jdk.dir =

# (str) Python-for-android git checkout
# p4a.git.checkout =

# (str) Platform build (relevant for android)
# android.platform.api = 21

# (list) included extensions
# kivy.include_extensions = [ ]

# (str) Kivy garden
# garden =

# (str) Cython version
# cython.version =

# (str) cruncher
# cruncher.type =

# (str) clustering
# clustering.enabled = 0

# (str) compression level
# compression.level = 0

# (str) verbose
# verbose.name =

# (str) verbose.downloader

# (list) Source patterns
# source.include_exts = py,jpg,png,atlas,kv,atlas,ttf,otf,ttcx

# (list) Presplash extras
# presplash.extras = [ ]

# (str) Presplash scale mode
# presplash.scale_mode =

# (str) Widget hunting
# widget_hunting.enabled =

# (str) Android shell user
# android.shell.user =

# (list) Android permissions
android.permissions = INTERNET, ACCESS_NETWORK_STATE, ACCESS_WIFI_STATE

# (list) Android pierce cert fingerprint
# android.pierce_cert_fingerprint =

# (list) Android cert
# android.cert =

# (list) Android certificates
# android.certificates =

# (list) Kivy logger channels
# kivy.logger =

# (str) Kivy log level
# kivy.log_level =

# (bool) Include narration
# narration.enabled =

# (bool) include editor
# include.editor = False

# (list) android gradle template
# android.gradle.template =

# (list) android gradle properties
# android.gradle.properties = [ ]

# (list) gradle cmake arguments
# android.gradle.cmake.arguments = [ ]

# (list) gradle cmake arguments
# android.ndk.
