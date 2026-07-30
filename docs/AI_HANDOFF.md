# PurrNest Site AI Handoff

## 2026-07-30 — Morning and 50/50 candidate scope

- Formal project path: `/Users/weijianliu/project/iosapp/purrnest-site`; branch: `feature/purrnest-morning-alarm`; base HEAD: `b9176d9b9637a862a58b06254a4e823ce6240116`.
- Updated `/`, `/privacy/`, and `/support/` for the local PurrNest build 5 candidate: future-seven-mornings planning, iOS 26+ AlarmKit reliability, honest iOS 17–25 preview-only behavior, inability to read Apple Clock, local Morning plan/system-ID storage, deletion that cancels PurrNest alarms, 50 tactile games, and current Lifetime Premium boundaries.
- Product differentiation remains `reliable system ringing + seven concrete future mornings + temporary changes without alarm copies + low-pressure cat companionship`. Premium adds up to eight named Work/School/Shift/custom plans with exactly one active, plus vacation mode; it does not paywall the weekly plan, one-date changes, either alarm sound, Snooze, or wake-up cat actions.
- The product and support pages now document the two public AlarmKit choices: high-volume progressive `PurrNest Rise` and Apple `System Default`. They explain that third-party apps cannot reuse named Clock sounds and that alarm loudness follows iPhone `Sounds & Haptics → Ringtone and Alerts`, not the Control Center media slider.
- Management UI now keeps the sole active plan first, Add a plan second, other saved plans last, and exposes independent Rename/Delete actions. Vacation quick lengths 7/14/30/90 days are direct controls, while custom end-date editing remains available.
- Local `python3 scripts/validate_site.py` passes all three pages after the app management changes. The build-5 distribution IPA and simulator screenshot gates are now complete; publishing this site through the feature-branch PR is the next independent release step. Build 5 upload remains separately blocked by Xcode account authentication.
- The site does not claim sleep analysis, forced wake tasks, ordinary-notification reliability, Apple Clock import, or medical outcomes.
- Until the feature-branch PR is merged and GitHub Pages reports a fresh successful build, the public site at `https://dylan120.github.io/purrnest-site/` remains the older scope. After deployment, reopen all three HTTPS routes and record the observed public content here before using the URLs in App Store Connect.

## 2026-07-29 — Initial App Store support site

- Formal project path: `/Users/weijianliu/project/iosapp/purrnest-site`.
- Product: `PurrNest: Focus & Relax` for iPhone on iOS 17 or later.
- Verified publisher and rights holder: `Dylan Liu`; public copyright: `© 2026 Dylan Liu`.
- Verified support/privacy contact: `dylan120liu@gmail.com`.
- Pages implemented: `/`, `/privacy/`, and `/support/`.
- The site describes the implemented local-data model, optional front-camera gaze response, optional read-only Health step access, optional approximate-location WeatherKit scenes, StoreKit Lifetime Premium, purchase restoration, and local-data deletion.
- Historical note superseded: the older scope is now deployed at `https://dylan120.github.io/purrnest-site/`, with `/privacy/` and `/support/` routes recorded in the iOS release facts. The Morning/50/50 changes above remain undeployed.
