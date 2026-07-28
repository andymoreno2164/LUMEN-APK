[app]

# Nombre visible de la aplicación
title = LUMEN OS Mobile Core

# Identificador interno
package.name = lumenos

# Dominio del paquete
package.domain = org.lumen

source.dir = .


# Archivo de inicio
source.main = main.py

# Archivos incluidos
source.include_exts = py,png,jpg,kv,json

# Versión
version = 0.1

# Pantalla vertical
orientation = portrait


# Librerías necesarias
requirements = python3,kivy


# Configuración Android
android.api = 35
android.sdk = 35
android.ndk = 25b
android.minapi = 24
android.accept_sdk_license = True

# Tu teléfono usa ARM64
android.archs = arm64-v8a

# Primer permiso
android.permissions = INTERNET


# Pantalla normal
fullscreen = 0


[buildozer]

log_level = 2
warn_on_root = 1
