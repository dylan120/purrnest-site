# PurrNest Site AI Handoff

## 2026-08-03 — 工作区目录迁移与独立仓库核验

- 正式项目路径迁移为 `/Users/weijianliu/project/iosapp/sites/purrnest-site`，Git 顶层目录已核对为该路径；下方历史记录中的旧绝对路径仅用于追溯，不再是有效项目入口。
- 当前最新代码位于 `feature/purrnest-ten-toys-site` 分支 `f23e5f37058fc912ef6a8311c999525507f57b6f`，已合入当前 `origin/main` `9b5787ba96cc15045885392e97af5367e4100a4f`，相对远端主线领先 3 个提交且无落后提交；迁移过程中未执行检出旧版本、重置或覆盖。
- 本次修正了迁移后的 iOS 权威文档链接；站点页面和产品事实没有因目录治理而改变。
- 验证命令：`python3 scripts/validate_site.py`、`git diff --check`、`git rev-list --left-right --count origin/main...feature/purrnest-ten-toys-site`、`git rev-parse --show-toplevel`。
- 待办：必须通过该仓库的 PR 将功能分支合入 `main`，再验证 GitHub Pages 的 `/`、`/privacy/`、`/support/`；禁止强推或用旧 `main` 覆盖功能分支。
- 旧工作区根仓历史的恢复入口由工作区治理记录统一维护；不得从旧根仓检出覆盖本独立仓库。

## 2026-08-02 — App Store wording audit synchronized locally

- Formal project path remains `/Users/weijianliu/project/iosapp/purrnest-site`; branch remains `feature/purrnest-ten-toys-site`. The site was compared against the current Build 12 iOS source and `docs/release/APP_STORE_RELEASE_1.0.md` before editing.
- Public-facing wording now calls the Playroom content `10 relaxing mini-games` rather than toys or conventional scored games, and explicitly states that the cat watches nearby and responds when tapped.
- The Lifetime Premium boundary now matches Build 12 exactly: 3 free and 7 Premium mini-games, 2 free and 30 Premium scenes, six current Premium cat actions, four presets plus Custom Palette, up to eight additional named Morning plans, Vacation Mode for up to 90 days, and up to eight different alarm times on one date. The included weekly plan, one alarm per date and all nine sounds remain free; the product is a one-time non-consumable with no subscription.
- Morning support now explains all nine free sounds, the eight in-app previews, the non-previewable System Default boundary and the system Ringtone and Alerts volume path.
- `python3 scripts/validate_site.py` must pass before deployment. This section records local source only; the existing GitHub Pages deployment still needs this branch merged and deployed, then `/`, `/privacy/`, and `/support/` reopened over unauthenticated HTTPS. No external deployment or pull request action was performed in this pass.

## 2026-08-01 — 10-material-toy scope prepared

- Formal project path: `/Users/weijianliu/project/iosapp/purrnest-site`; branch: `feature/purrnest-ten-toys-site`; base HEAD: `c186b7d04c123789a21a2dfec7bfde6036e519ef`.
- Updated the product page and README from the superseded 50-game / 47-game / 48-scene language to the current 10 crafted material toys and 32 photo scenes. The free/Premium boundary is now three free toys plus seven Premium toys, two free scenes plus 30 Premium scenes, with the current theme and multiple-alarm benefits and an explicit no-subscription statement.
- The deterministic site validator now requires the current material-toy and scene facts and rejects the superseded 50/47/Bubble Wrap claims. Privacy and support behavior did not change.
- Public deployment is not yet recorded in this section. Merge/deploy this branch through the site repository workflow, then reopen `/`, `/privacy/`, and `/support/` over unauthenticated HTTPS and record the workflow/commit evidence here.

## 2026-07-31 — Morning scope deployed publicly

- Pull request [#1](https://github.com/dylan120/purrnest-site/pull/1) was merged into `main` as merge commit `a78533a7c2545cc0ea6f15ab1ea7a018d720d8b6`.
- GitHub Pages workflow `pages-build-deployment #2` completed successfully after the merge.
- Public browser verification passed for the unauthenticated HTTPS routes `https://dylan120.github.io/purrnest-site/`, `https://dylan120.github.io/purrnest-site/privacy/`, and `https://dylan120.github.io/purrnest-site/support/`.
- The deployed pages were reopened and confirmed to contain the current Morning/AlarmKit compatibility boundary, seven-morning management model, `PurrNest Rise` and `System Default` guidance, 50 differentiated tactile activities, 50 scenes, named Lifetime Premium plans, vacation mode, purchase-restore help, and the verified contact `dylan120liu@gmail.com`.
- Deployment evidence is being recorded from branch `chore/purrnest-site-deployment-handoff`; no iOS source, simulator, device, Xcode project generation, or shared DerivedData was touched during deployment verification.

## 2026-07-30 — Morning and 50/50 candidate scope

- Formal project path: `/Users/weijianliu/project/iosapp/purrnest-site`; branch: `feature/purrnest-morning-alarm`; base HEAD: `b9176d9b9637a862a58b06254a4e823ce6240116`.
- Updated `/`, `/privacy/`, and `/support/` for the local PurrNest build 5 candidate: future-seven-mornings planning, iOS 26+ AlarmKit reliability, honest iOS 17–25 preview-only behavior, inability to read Apple Clock, local Morning plan/system-ID storage, deletion that cancels PurrNest alarms, 50 tactile games, and current Lifetime Premium boundaries.
- Product differentiation remains `reliable system ringing + seven concrete future mornings + temporary changes without alarm copies + low-pressure cat companionship`. Premium adds up to eight named Work/School/Shift/custom plans with exactly one active, plus vacation mode; it does not paywall the weekly plan, one-date changes, either alarm sound, Snooze, or wake-up cat actions.
- The product and support pages now document the two public AlarmKit choices: high-volume progressive `PurrNest Rise` and Apple `System Default`. They explain that third-party apps cannot reuse named Clock sounds and that alarm loudness follows iPhone `Sounds & Haptics → Ringtone and Alerts`, not the Control Center media slider.
- Management UI now keeps the sole active plan first, Add a plan second, other saved plans last, and exposes independent Rename/Delete actions. Vacation quick lengths 7/14/30/90 days are direct controls, while custom end-date editing remains available.
- Local `python3 scripts/validate_site.py` passes all three pages after the app management changes. The build-5 distribution IPA and simulator screenshot gates are now complete; publishing this site through the feature-branch PR is the next independent release step. Build 5 upload remains separately blocked by Xcode account authentication.
- The site does not claim sleep analysis, forced wake tasks, ordinary-notification reliability, Apple Clock import, or medical outcomes.
- Superseded deployment note: the feature-branch PR and public rollout were pending at this point. The 2026-07-31 section above records the completed merge and public verification.

## 2026-07-29 — Initial App Store support site

- Formal project path: `/Users/weijianliu/project/iosapp/purrnest-site`.
- Product: `PurrNest: Focus & Relax` for iPhone on iOS 17 or later.
- Verified publisher and rights holder: `Dylan Liu`; public copyright: `© 2026 Dylan Liu`.
- Verified support/privacy contact: `dylan120liu@gmail.com`.
- Pages implemented: `/`, `/privacy/`, and `/support/`.
- The site describes the implemented local-data model, optional front-camera gaze response, optional read-only Health step access, optional approximate-location WeatherKit scenes, StoreKit Lifetime Premium, purchase restoration, and local-data deletion.
- Historical note superseded: the older scope is now deployed at `https://dylan120.github.io/purrnest-site/`, with `/privacy/` and `/support/` routes recorded in the iOS release facts. The Morning/50/50 changes above remain undeployed.
