# Sports Talent Assessment — Frontend (Flutter)

Mobile app for recording movement videos (vertical jump, sprint, squat),
sending them to the Flask backend for AI pose analysis, and showing scored
results, history, and a leaderboard.

## Setup

```bash
cd frontend
flutter pub get
flutter run
```

Make sure the backend is running first (see `../backend/README.md`).

## Configure the API URL

Edit `lib/utils/app_config.dart`:

```dart
static const String baseUrl = "http://10.0.2.2:5000/api"; // Android emulator
```

- **Android emulator** → `http://10.0.2.2:5000/api`
- **iOS simulator** → `http://localhost:5000/api`
- **Physical device** → `http://<your-machine-LAN-IP>:5000/api` (phone and
  computer must be on the same Wi-Fi network)

## App structure

```
lib/
├── main.dart                 # app entry, theme, root router
├── models/                   # User, Assessment, LeaderboardEntry
├── services/api_service.dart # all HTTP calls to Flask
├── providers/auth_provider.dart  # auth state + token persistence
├── screens/
│   ├── splash_screen.dart
│   ├── login_screen.dart / register_screen.dart
│   ├── home_screen.dart       # dashboard with assessment picker
│   ├── record_screen.dart     # capture/pick video, upload
│   ├── result_screen.dart     # score + metrics + feedback
│   ├── history_screen.dart
│   └── leaderboard_screen.dart
└── utils/app_config.dart     # API base URL + assessment type metadata
```

## Permissions

Add camera/microphone/storage permissions before building for real devices:

**Android** (`android/app/src/main/AndroidManifest.xml`):
```xml
<uses-permission android:name="android.permission.CAMERA"/>
<uses-permission android:name="android.permission.RECORD_AUDIO"/>
```

**iOS** (`ios/Runner/Info.plist`):
```xml
<key>NSCameraUsageDescription</key>
<string>Used to record your movement for AI assessment</string>
<key>NSMicrophoneUsageDescription</key>
<string>Used to record audio with assessment videos</string>
<key>NSPhotoLibraryUsageDescription</key>
<string>Used to select assessment videos from your gallery</string>
```

## Next steps for production

- Swap `image_picker`'s camera mode for the `camera` package if you want a
  custom capture UI (e.g. an on-screen skeleton/alignment guide while filming).
- Add background upload + polling for long videos instead of waiting on one
  request (the backend's `status: processing` field is already designed for
  this).
- Add push notifications for when an assessment finishes processing.
