[app]
title = Aac
package.name = aac
package.domain = org.aac
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.api = 33
android.build_tools_version = 33.0.2
p4a.fork = kivy
p4a.branch = 2024.01.21

android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
