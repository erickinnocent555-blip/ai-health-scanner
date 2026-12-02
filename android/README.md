# AI Health Scanner Android

Native Android application scaffold plan.

## Selected stack
- Kotlin
- Jetpack Compose
- CameraX for camera preview and torch capability
- AndroidX BiometricPrompt for local biometric authentication
- Credential Manager/passkeys for account sign-in where supported

## Security boundaries
BiometricPrompt reports whether local device authentication succeeded. The app must not expect to receive a fingerprint image or fingerprint template. Do not store biometric material.

## First implementation milestone
Create the Android Studio project, add a bilingual Compose shell, verify camera permission and CameraX torch behaviour on physical devices, then add authentication. No health records or real patient data are stored in this scaffold yet.

The current website prototype remains available at the repository's GitHub Pages URL while the native app is developed separately.
