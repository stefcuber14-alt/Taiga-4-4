# Taiga 4x4 — Android app

The game source remains in the repository root. The `www/` folder is the copy used by the Android app; keep it in sync when the game is updated.

## Build the Android project

Requirements: a computer with Node.js 24+, Android Studio 2026.1.4 or newer, and an Android SDK (API 26 or newer).

From this repository folder, run:

```bash
npm install
npx cap add android
npx cap sync android
npx cap open android
```

Android Studio opens the native project. Wait for Gradle sync, then choose **Build → Build Bundle(s) / APK(s) → Build APK(s)**. Android Studio will show where it saved the APK.

For later game updates, copy the updated website `index.html` into `www/index.html`, then run:

```bash
npx cap sync android
```

The app loads the game from its bundled local files. Three.js and Google Fonts are currently loaded from their existing online CDN URLs, so those resources need an internet connection.

## Notes

- This repository contains the Capacitor setup and web assets, not a prebuilt APK or the generated `android/` native project.
- The original `taiga-4x4-download.html` is not modified.
