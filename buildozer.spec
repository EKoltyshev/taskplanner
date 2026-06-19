[app]
title = Task Planner
package.name = taskplanner
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,json,csv
version = 1.0
requirements = python3,kivy==2.3.0,kivymd==1.1.1,plyer
orientation = portrait
fullscreen = 0
icon.filename = icon.png
android.permissions = INTERNET,POST_NOTIFICATIONS,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
android.api = 35
android.minapi = 23
android.ndk = 25b
android.archs = arm64-v8a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
