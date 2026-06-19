# Task Planner APK build через GitHub Actions

## Как собрать APK

1. Создай новый репозиторий на GitHub.
2. Загрузи в него все файлы из этой папки, включая скрытую папку `.github`.
3. Открой вкладку **Actions**.
4. Выбери workflow **Build Android APK**.
5. Нажми **Run workflow**.
6. После завершения сборки открой последний запуск и скачай APK в разделе **Artifacts**.

## Структура проекта

- `main.py` — приложение Kivy/KivyMD.
- `icon.png` — иконка приложения.
- `buildozer.spec` — настройки Android-сборки.
- `.github/workflows/build-apk.yml` — облачная сборка APK.

## Если сборка упадёт

Чаще всего проблема бывает в версиях Kivy/KivyMD или Android permissions. В этом случае пришли лог ошибки из GitHub Actions.
