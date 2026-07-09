name: sports_talent_app
description: AI-powered sports talent assessment mobile app
publish_to: "none"
version: 1.0.0+1

environment:
  sdk: ">=3.3.0 <4.0.0"

dependencies:
  flutter:
    sdk: flutter
  cupertino_icons: ^1.0.6

  provider: ^6.1.2          # state management
  http: ^1.2.1              # API calls
  shared_preferences: ^2.2.3 # persist JWT token locally
  camera: ^0.10.6            # record assessment videos
  video_player: ^2.9.1       # preview recorded video before upload
  image_picker: ^1.1.2       # fallback: pick existing video from gallery
  fl_chart: ^0.68.0          # score / progress charts
  intl: ^0.19.0

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^4.0.0

flutter:
  uses-material-design: true
