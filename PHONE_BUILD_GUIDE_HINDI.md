# VoxBridge AI: sirf phone se APK build karne ka tareeka

## A. GitHub par project upload
1. Chrome me github.com kholen, account sign in/create karein.
2. `+` > New repository. Name: `VoxBridgeAI`, Public/Private choose karein, Create repository.
3. Repository me `Add file` > `Upload files` par tap karein.
4. ZIP ko pehle phone par extract karein. Extracted `voxbridge` folder ke andar ki files/folders (app, .github, build.gradle, settings.gradle, server.py, README) repository ke upload page par upload karein. `.github` folder upload ke liye GitHub browser UI me mushkil ho sakta hai; agar upload ke dauran hidden folder na aaye, workflow ko alag se add karein (neeche C).
5. Commit changes.

## B. APK download
1. Repo > Actions tab. `Build VoxBridge APK` workflow run hona chahiye.
2. Agar workflow disabled ho, Actions enable karein.
3. Build complete hone par green tick aaye; run page ke neeche Artifacts me `VoxBridge-debug-apk` download karein.
4. ZIP artifact extract karein, `app-debug.apk` install karein. Android install permission maang sakta hai.

## C. Agar workflow file upload nahi hui
GitHub repo > Add file > Create new file. Filename:
`.github/workflows/build-apk.yml`

File me ZIP ke project ke andar di hui `.github/workflows/build-apk.yml` file ka text paste karke commit karein.

## D. Backend zaroori hai
Prototype app audio ko server par bhejti hai. Server deploy/run karna aur Android app me server URL set karna abhi alag step hai. API usage par paise lag sakte hain. Apni API key public repository ya APK me mat daalein.

## Limits
- Ye prototype hai, tested/finished consumer app nahi.
- Android internal audio capture ke liye consent aur source-app support zaroori hai.
- DRM/protected streaming audio restrictions ko bypass nahi karta.
- Build workflow debug APK banata hai, Play Store release/signed production APK nahi.
