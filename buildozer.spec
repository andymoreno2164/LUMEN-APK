[app]

title = LUMEN OS

package.name = lumenos

package.domain = org.lumen

source.dir = .

source.main = main.py

source.include_exts = py,png,jpg,kv,json

source.exclude_dirs = __pycache__

version = 0.1

orientation = portrait

requirements = python3,kivy

android.api = 35
android.sdk = 35
android.ndk = 25b
android.minapi = 24

android.accept_sdk_license = True

android.archs = arm64-v8a

android.permissions = INTERNET

fullscreen = 0


[buildozer]

log_level = 2

warn_on_root = 1
