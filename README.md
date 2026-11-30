# VoxBridge AI (Android prototype)

A starter project for chunk-based playback audio capture, speech transcription, translation, and AI voice playback. Audio capture is subject to Android's playback-capture rules and the source app's restrictions. DRM/protected content is not bypassed.

## Backend setup
1. Install Python 3.10+.
2. `pip install flask openai`
3. Set your API key: `export OPENAI_API_KEY='your-key'` (Windows PowerShell: `$env:OPENAI_API_KEY='your-key'`).
4. Run `python server.py`.

## Android setup
1. Open this folder in Android Studio (Jellyfish or newer recommended).
2. Allow Gradle sync; install SDK 35 and Gradle plugin dependencies if prompted.
3. For an Android emulator, the default URL `http://10.0.2.2:5050/dub` points to the host machine. For a real phone, replace it with the PC's LAN IP, and ensure the phone and PC share Wi-Fi. Use a trusted network only; HTTP is used for this local prototype.
4. Run app, grant microphone permission and playback-capture consent, then start listening.

## Notes
- This is a proof of concept, not a finished release app. It processes 5-second audio chunks, so expect delay and possible chunk boundaries.
- Some applications do not allow playback capture. The app cannot defeat DRM, secure audio, or platform restrictions.
- The backend sends audio to OpenAI APIs for transcription and voice generation. Keep API credentials server-side, not in the Android app. API usage may incur costs.
- Android audio capture may need adjustment for device-specific behavior; check Logcat if capture fails.
