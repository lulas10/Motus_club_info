[app]
title = Motus
package.name = motus
package.domain = org.alper
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,txt
source.exclude_dirs = .venv,.git,.github,.buildozer,bin,__pycache__
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.permissions =
android.api = 36
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.skip_update = True
android.allow_backup = True
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 1
