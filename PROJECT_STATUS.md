# PROJECT_STATUS.md
Updated 2026-12-12 (session 12: 0.20.2.6 on Linux/Windows/macOS; session 10; session 9 end; RESUME: see "SESSION 9 RESUME" below RESUME HERE).

## HANDOFF (read this first) - end of session 2, 2026-10-21
**State:** working Linux desktop browser (Helium, Chromium 155.0.8059.84). Patch series `patches/series` = 56 patches (0001-0057; 0044 was removed on purpose). Last build OK (compile59). Not a git repo, nothing committed or published. Snapshots: `designs/session2-start/` (before this session), `designs/toggle_bar_browser/` (with the sidebar privacy toggle bar, since removed), `designs/session2-end/` (now: patches, scripts, docs).
**Run:** `scripts/run.sh <profile>` (real window). Rebuild: `scripts/compile.sh` (Docker; 4-16 min). **See the UI yourself:** `scripts/shot_virtual.sh <out.png> [browser args]` (private Xvfb display, screenshots only that display, vertical layout pre-seeded) - use it instead of asking the user for screenshots. Do NOT screenshot the real desktop. Headless `--screenshot` only shows page content, not browser chrome.
**Tests (all in `scripts/`):** `test_privacy_mode.sh`, `test_performance_mode.sh`, `python3 -I test_isolated_tabs.py` (cookie isolation, popups, permissions; 2 checks flaky about a hidden-tab timer), `test_isolated_wipe.py`, `test_isolated_disk.py`, `test_isolated_recent.py`, `test_isolated_blank.py` (about:blank start LEAKS by design of Chromium; chrome:// start is isolated).
**Done this session (details in the SESSION 2 section below):** window-controls bar that drops down and pushes the page (0033, 0042); smoother tab animation (0043); new tab page = greeting "Good <time> User!", search field, glass tiles, Low/Medium/High switch with "Recommended" tag, Performance mode switch (0034-0040, 0046-0048); sidebar footer lock menu for privacy level (0041); first-run DNS step (0039); privacy bug fix background_mode (0045); isolated tabs: menu entry "New isolated tab" below Incognito + Ctrl+Alt+N, own in-memory storage per tab, popups stay in container, permissions denied, no history/session/recently-closed traces, wipe on close, sidebar badge dot (0049-0057).
**Biggest unverified items:** menu entry and Ctrl+Alt+N never clicked in a real window by me; DNS page never seen and DoH never observed in use; performance mode saving not measured; the user must click-test the homepage switches; horizontal layout untouched by the new features; downloads from isolated tabs hit the real disk and are not blocked; password-save prompts and clipboard writes in isolated tabs not blocked; about:blank popup case in isolated tabs untested (possible fallback to shared storage); the 56-patch series has never been replayed on a pristine tree.
**Next (user's list):** (1) isolated mode: fix/test the about:blank popup hole, block or redirect downloads, password manager, clipboard write; (2) item 4 general speed outside performance mode (measure first); (3) restyle: horizontal layout, menus/popups, Settings and onboarding pages; (4) wallpaper image behind the new tab page and privacy chip (dropped: weather, tracker counter unless uBO stats readable); (5) red hover tint on window close; (6) DNS: visual check and a real-use test; (7) update CLAUDE.md (still says six presets; the product uses three modes) and ARCHITECTURE.md/PLATFORM_SUPPORT.md with this session's decisions; (8) run the series on a pristine tree.
**User preferences seen this session:** wants to review changes before big edits when asked ("show me what changes"); wants honest "not verified" notes; decides between options quickly (picked option 1 even with the URL-hiding trade-off, later reverted it); likes the new tab page and drop-down window bar; wants the browser to stop looking like stock Helium.

- SESSION 13f (2026-12-28): RELEASE CANDIDATE 0.23.4.2 (Linux). The first 159 build had chrome_pgo_phase=0; full rebuild with PGO and symbol_level=0 took 3h32m (-j 12, build/compile159-pgo2.log). Bench vs no-PGO (N=5, headless): wall 1.15x, DOM 1.35x faster. All 36 test scripts pass on it. AppImage build/release/heliumpp-0.23.4.2-x86_64.AppImage sha256 d33b1177...2073 (168872440 bytes). package_appimage.sh now refuses builds without official/PGO flags or that do not start. release_sign.sh writes the v2 manifest (owner applied it); latest.json EXPIRES 60 days after signing for 0.20.2.7+ clients: re-sign and re-upload before then. Next: owner signs, then publish (needs owner OK). Draft notes: build/release/notes-0.23.4.2.md.
- SESSION 13e (2026-12-26): STARTUP CRASH IN EVERY 159 BUILD, fixed; VERIFIED ON MACOS (run 52012940700: compiled, packaged, smoke test passed, dmg + window screenshot in build/mac159-ok). VERIFIED ON WINDOWS CI (run 52007470452: compiled, packaged, portable build starts headless and loads a page; installer not run). LINUX REBUILT AND TESTED 2026-12-28 (2.5 min incremental): starts, all 36 scripts/test_* pass on the 159 binary with HELIUM_BIN set (test_update.sh takes ~9 min, its background case waits 320 s). test_web_sidebar.py had a test bug (assumed the CDP target order, closed the wrong tab), fixed. Not done on 159: screenshots/visual check, real desktop use, sidebar and onboarding on macOS/Windows. Owner tried it on the Linux desktop: looks fine; merged to main 2026-12-28. Next: release decision (scripts/release_sign.sh needs the v2 manifest change first). Helium 0.23 sets a request filter on chrome-untrusted://resources and our font patch set one too; WebUIDataSourceImpl allows one, so a CHECK killed the browser at startup (exit 133). Confirmed on macOS (CI backtrace) and on the Linux binary; Windows has the same code. Fix: one shared filter (end of 0125, resume delta resume-shared-resources-filter.patch). CORRECTION: the 13c test results were NOT from the 159 binary; the test scripts had build/src (Chromium 156) hard-coded. They now all take HELIUM_BIN=<binary> (159: $PWD/build/src159/src/out/Default/helium). Windows CI now starts the portable build after packaging. Mac crash diagnosis without compiling: "macOS build" with diagnose-run=<run id>.
- SESSION 13d (2026-12-24): CI moved to Helium 0.23.4.1 (helium-windows a2c0cdd, helium-macos b15ddb2). WINDOWS 0.23.4.2 BUILT (run 51564669420, unsigned, installer + portable zip, not run on a Windows PC yet). Fixes needed: hook_build_py.py rewritten for helium-windows' new scripts/ layout (+ -k 0), make_packages.py uses scripts.installer, symbol_level now in helium-chromium/flags.gn, windows/linux-context.patch removed (Linux patches are in the shared series now), WorkspaceSwitcher duplicate AcceleratorTarget base (0021/0123), OnEvent using-declaration (0013), -Werror fixes in fingerprint_report.cc/helium_theme.cc (allow_unsafe_buffers) and helium_aliases.cc (constant-folded platform test). Resume deltas live in patches/resume-*.patch (not in series; Windows/macOS resume runs apply them to a saved tree). MACOS: patches all apply (needs gpatch: BSD patch rejected 0106), compile reached stage 3, failed on the same OnEvent error; resume runs keep being cancelled because GitHub has no free macOS arm64 runner (build/mac_retry.sh re-dispatches). Failed stages save no tree, so a failed hop is redone from the previous hop's tree.
- SESSION 13c (2026-12-23): CHROMIUM 159 BUILD OK. build/src159 compiled (Helium++ 0.23.4.2, Chromium 159.0.8154.112, ~4859 final steps after fixes; use `MEM=13g SRC=src159/src scripts/compile.sh -j 12 chrome -k 0`). Compile fixes: wayland protocol dup, x11 GetAtom, HIBP PasswordString, sidebar lint disable, omnibox controller ref, FrameStyle::kGlass re-added (0103). (WRONG, see 13e: these ran on the 156 binary) Tests PASS on the 159 binary: isolated_tabs, isolated_downloads, isolated_wipe, isolated_clipboard, hibp, web_sidebar, privacy_flags_profiles. NOT run yet: the other test_* scripts, screenshots, test_update.sh. Branch chromium-159 not pushed/merged; Windows/macOS CI pins still 0.20.2.1.
- SESSION 13b (2026-12-22): CHROMIUM 159 REBASE (owner said go), branch `chromium-159` (main stays the 0.20.2.7 / Chromium 156 line).
  Base: Helium 0.23.4 (helium-chromium e90dedf, helium-linux 0.23.4.1) in research/helium-chromium-159 + helium-linux-159
  (git worktrees). Tools: scripts/prepare_source159.sh <dest> (dry-runs each patch first, stops at the first that fails),
  scripts/step159.sh [finish] (start refresh of the failing patch, show rejects; finish rewrites it), retarget159.sh (patch
  target file moved), amend159.py (same edit in both trees + the patch), rebrand_names.py (0058 as a regex: reproduces all
  2235 old lines), scripts/compile.sh now takes SRC=src159/src. Trees: build/pristine159 (diffs), build/src159 (compile).
  RESULT: all 166 patches apply (was 182). Dropped as obsolete (upstream did it): 0157 sync vault, 0162 canvas unsafe buffers,
  0167 noise token dtor, 0168 inline virtual bodies; clipboard "secret" hint hunk of 0161 (Chromium has it now); six version
  patches -> one 0113-version-0.23.4.2 (our next version = 0.23.4.2). Moved code: colour mixers -> helium_chrome_color_mixer.cc,
  NTP html/ts restructured, tab_helpers.cc -> tabs/tab_features.cc, pinned layout -> pinned_tab_container_view_vertical_layout.cc,
  our isolated/focus sources now listed in chrome/browser/BUILD.gn. Upstream Helium 0.23 has its own "containers"/"isolated
  window" feature (IDC_NEW_ISOLATED_WINDOW): different names, but check for behaviour overlap. NOT done: compile (running:
  build/compile-159.log, 84758 steps, -j 8), any test, args.gn is upstream flags + ours with chrome_pgo_phase=0 (no PGO profile
  fetched), Windows/macOS CI pins still 0.20.2.1, README/release. Replay check of the whole series on a fresh tree not run
  after the last amends. Isolated-tab wipe/clipboard/sidebar tests must all be rerun on the 159 binary.

- SESSION 13 (2026-12-22): security pass, version 0.20.2.7 (0181). 0179+0182: updater needs a signed issue time
  ("issued" + "signature2", v2 text), refuses manifests older than 60 days, refuses redirects to non-https;
  0180: isolated tabs count as off the record, so the HIBP check sends nothing from them. test_update.sh 11/11 PASS
  incl. new expired-replay and issued-not-signed cases; test_isolated_tabs, test_isolated_downloads PASS. HIBP isolated
  case has no test. TODO: scripts/release_sign.sh must also write "issued" + "signature2" (hook blocked Claude from
  editing it) before any release, or 0.20.2.7 clients reject the manifest. Not done: Chromium is 156.0.8078.73, stable
  is 159.0.8154.112 and upstream Helium is 0.23.4 (big rebase, own decision); update fetch has no privacy-level opt-out.
  No release made; Windows/macOS 0.20.2.7 not built.

- SESSION 12 (2026-12-10..12): 0.20.2.6 RELEASED on all three desktops (owner approved), v0.20.2.6-alpha = Latest.
  Linux AppImage sha256 5104910d...f263 (160594424 bytes), latest.json signed by owner, verified against
  kUpdatePublicKey; test_update PASS. Windows run 48573894951 (installer 3620d232...664a, zip f579face...a8d2).
  macOS run 48923705110: first macOS release, arm64 dmg 9365e136...948b, unsigned; CI smoke test PASS
  (--version 0.20.2.6, opens example.com, own heliumpp data dir). Not run on a real Windows PC or Mac.
  Fixes: 0177 (IDC_RESTORE_WINDOW is Linux/Windows only: Mac compile error), 0178 (non-dict workspace prefs no
  longer CHECK-crash; scripts/test_workspaces_bad_pref.py 3/3). macOS CI hops lost work: bsdtar's default format
  truncates mtimes and siso's .siso_fs_state then sees outputs as stale; macos-stage.yml now packs with
  --format pax (after it: hop 3 skipped 73045 steps, built in 1h45m). README: screenshots (docs/images).
  macOS menu bar said "Helium": CFBundleName = PRODUCT_SHORTNAME; macos/patches/0001 now sets Helium++
  (resumed run 49070383983 uses macos/resume/0001-mac-shortname.patch). The classic tab strip in the CI screenshot
  is only --no-first-run skipping onboarding, which sets the vertical layout for new profiles; not a bug. macOS signing/notarization and Intel build not done.

- SESSION 11 (2026-11-24): Windows CI run 45022012681 failed linking services_network_network_service.dll:
  undefined variations::kClientDataHeader (ungoogled drops its definition; network_context.cc calls the
  net::URLRequest overload under ENABLE_REPORTING). 0158 restores the one-line definition (header still never
  sent). Linux compile OK; committed 607014e + pushed (owner OK). Windows run 45387619184 started 2026-11-24
  11:48Z, resumed from 45022012681's saved tree + 0158; ETA ~2026-11-25 05:00Z. NOT verified until it finishes.
  0159-sidebar-window-drag: the web sidebar page reports its top row + the buttons in it (mojom SetCaptionRegion);
  HeliumSidebarWebView::IsPositionInWindowCaption -> VerticalTabStripRegionView -> frame HTCAPTION, so the empty
  part of the row drags the window (native move: Wayland/X11/Windows snap, double-click maximize).
  COMPILED OK (Linux, -j 4). TESTED: new scripts/test_sidebar_drag.py PASS (Xvfb + stand-in EWMH WM; XTest press
  + drag: row gap sends _NET_WM_MOVERESIZE move, Reload button / tab list / page do not); test_web_sidebar PASS.
  Note: Linux caption moves start only after the drag threshold (press alone does nothing).
  NOT checked: real KWin/GNOME/Wayland drag by hand, Windows (next CI run), classic look and collapsed rail.
  Design gap: at 232 px the row is nearly full of buttons (only an 8 px gap + row padding to grab).
  0160-sidebar-drag-band (owner chose "taller top row"): 8 px empty band above the row's buttons (default look only;
  classic unchanged) and the drag region now starts at the page's top edge, full width (~16 px band + gutters).
  TESTED: test_sidebar_drag PASS incl. new band check; test_web_sidebar PASS; shot build/audit/drag-band/.
  0161-isolated-clipboard-no-history: copies from isolated tabs (partition "heliumisolated") are marked off the
  record like incognito (ClipboardHostImpl); Linux ClipboardOzone now honours kNoLocalClipboardHistory by offering
  x-kde-passwordManagerHint=secret (Klipper/CopyQ skip it; also applies to incognito copies on Linux, which before
  went to clipboard history). Copy itself still works. Windows/macOS already honour the flag natively.
  TESTED: new scripts/test_isolated_clipboard.py PASS (Xvfb, real X CLIPBOARD read via Xlib: normal copy no hint,
  isolated copy has hint=secret, both hold their text); test_isolated_tabs 13/13, test_isolated_downloads,
  test_isolated_blank PASS. NOT covered: browser-side copies from an isolated tab (context menu "Copy link
  address", address bar copy) go through other writers; GNOME clipboard extensions that ignore the KDE hint;
  Windows (next CI). Isolated-tab password manager off since 0071 but still UNTESTED (autofilled values are hidden
  from page JS until user interaction; needs a seeded Login Data + UI-level check).
  Windows run 45387619184 FAILED after ~2 h (resume from 45022012681 worked: 34985 steps left):
  helium_noise/canvas_noising_helper.cc(527,535) -Wunsafe-buffer-usage as error (Helium's reinterpret_cast spans;
  Linux never warns: no Chromium clang plugin there). Unexplained: the 2026-11-04 Windows run compiled this file OK.
  0162-windows-canvas-noise-unsafe-buffers wraps both in UNSAFE_BUFFERS (lengths come from pixels.size()). Linux
  compile OK. Saved tree of 45022012681 (build-artifact-x86_64, 10 GB) expires 2026-11-26 18:01Z; after that a
  Windows run starts from scratch (~23 h).
  Commit + push of 0159-0162 was refused by the Claude Code permission check (auto mode) while the owner was away;
  nothing pushed, so no new Windows run. The owner must push (or allow it) and start the run before 2026-11-26 18:01Z.
  0163-isolated-browser-copies-no-history: browser-made copies from isolated tabs also skip clipboard history:
  page context menu "Copy link address"/"Copy link text" (RenderViewContextMenu; now also incognito, which upstream
  never marked) and the address bar (OmniboxViewViews, copy + X selection). TESTED: test_isolated_clipboard.py
  extended with real X input (Ctrl+L Ctrl+C; right-click link + "e"): normal no hint, isolated hint, all PASS.
  0164-sidebar-arrow-keys: ArrowUp/Down/Home/End move focus between tab rows and folder headers (Enter/Space then
  activates, existing). TESTED: 3 new checks in test_web_sidebar.py PASS.
  Password manager test BLOCKED: in a test profile with credentials_enable_service=true, chrome://password-manager-
  internals still logs "Saving disabled / DROP the password" for a NORMAL tab, so isolated vs normal cannot be
  compared yet. IsIsolatedWebContents is correct (partition check). The internals log never shows "SSL errors
  present", so IsFillingEnabled returns before it: likely GetProfilePasswordStore() null in the test profile
  (--password-store=basic, Xvfb), else opaque origin / pref off at runtime. Next: check the store. Probe: build/audit/pw_probe.py norm|iso.
  REGRESSION 2026-11-24 (build with 0159-0164): scripts/run_regression.sh 0164 -> 0 failed, no flaky reruns
  (build/audit/regression-0164.txt).
  2026-11-25: committed + pushed (93f97c1); Windows run 45532831893 started (resume 45022012681, patches 0158-0164).
  0165-sidebar-tab-menu: right click (or menu key) on a web-sidebar tab row opens Chromium's own tab context menu
  (TabMenuModel + TabContextMenuController, as the native vertical strip). Page sends ShowTabMenu(tab id, x, y); handler
  accepts only a tab of its window and 0..10000 coords. test_web_sidebar.py: right click + "d" (XTest) duplicates a tab:
  PASS, whole test PASS. committed + pushed 6d7c2fa; not in the running Windows build. Menu look on a real desktop not checked.
  0166-sidebar-drag-drop: drag tab rows / essentials tiles onto rows (before/after), folder heads (top third: before
  the folder, rest: into it) or the list's empty end; one tabs_api MoveNode per drop (index converted to the service's
  tab counting: pinned absolute, list from first unpinned tab, folder from its first tab). Page-only (TS/CSS).
  scripts/test_sidebar_dnd.py (real XTest drags, Xvfb :92): reorder before/after/end + order after a fresh snapshot:
  PASS; test_web_sidebar.py still PASS. Untested: folder and pinned drops (no folder/pin in the test), dragging whole
  folders (not supported). Known: a tab dropped at the very front of the folder right below it lands second.
  Committed.
  Windows run 45532831893 FAILED at 15678/34985: chromium-style "needs an explicit out-of-line destructor" in upstream
  content/browser/helium_noise/noise_token_data.h (Linux build has no style plugin). Fix 0167-windows-noise-token-dtor
  (Linux build OK), pushed 239ad98. Failed runs save no tree: new run 45670104379 resumes 45022012681 with 0158-0167.
  Run 45670104379 FAILED in stage 2: inline virtual bodies (chromium-style) -> 0168. Run 45767363546 passed all C++ to
  12550/25459, then FAILED: backtick in a CSS comment (0128, new_tab_page/app.css) ends the generated css.ts template
  string -> 0169. args.gn has no clang_use_chrome_plugins line (default on), so more style errors are possible.
  Owner 2026-11-26: Windows CI fix loop (commit, push, start run) runs without asking.
  Run 45806587429 FAILED at 15092/25459: dns_sd_registry.cc uses a member upstream removed for
  enable_service_discovery=false. ROOT CAUSE of all Windows style errors: apply_ours.py makes out/Default/fonts
  before build.py writes args.gn, and build.py --ci skips args.gn when out/Default exists, so gn used Chromium
  defaults (debug, chromium-style plugin on, service discovery on, no codecs/official/PGO). hook_build_py.py now
  makes build.py test out/Default/args.gn. Old trees are debug: fresh run (no resume) needed.
  Run 45863779497 (fresh, official config, 76162 steps) SUCCEEDED in 3 stages (2026-11-27 07:00Z):
  heliumpp_0.20.2.4_x64-installer.exe + -windows.zip (fonts included), downloaded to
  build/windows-artifacts/45863779497/. Not run on Windows yet, unsigned, not released. Includes 0170 (a resume with it found it already applied).
  RELEASED v0.20.2.4-alpha (owner approved 2026-11-27), marked Latest: Linux AppImage sha256 c320782c...0511
  (160598520 bytes, signed latest.json, signature verified against kUpdatePublicKey) + Windows installer/zip.
  RELEASED v0.20.2.5-alpha (owner approved 2026-11-28), Linux only: version patch 0173 + GPU fix 0171 (Wayland render
  node retry; Ozone-only, so Windows stays on 0.20.2.4). AppImage sha256 20c17caa...022a, 160594424 bytes, signed
  latest.json verified. x86-64-v3 build (0172, out/V3) measured within noise of the normal build (build/audit/bench-v3.txt): not shipped.
  After 0.20.2.5 (2026-11-28): 0174 keeps the render node retry if the compositor resends its main device (marker
  switch heliumpp-render-node-retried); owner ran it: smooth. 0175 marks Ctrl+Shift+C / tab menu Copy link / WebUI
  omnibox popup copies off the record for isolated and incognito tabs. TESTED: test_isolated_clipboard 20/20 (new
  Ctrl+Shift+C check), isolated tabs/blank/noopener/downloads PASS. Web sidebar parity items (drag and drop, tab menu,
  collapsed rail, keyboard nav) are all in already. Password manager in isolated tabs still untested.
  MACOS (2026-11-28, owner approved, CI fix loop without asking like Windows): .github/workflows/macos.yml +
  macos-stage.yml (12 hops, free macos-latest arm64 runner: 3 cores, 7 GB RAM; final link may run out of memory).
  helium-macos pinned 2db5863 (0.20.2.1); our series applied at the end of prepare_sources (macos/hook_shared_sh.py,
  macos/apply_ours.py -> windows/apply_ours.py with platform='macos'). macos/pre.patch + patches/0002: Helium's
  system-translate UMA slot 173 clashed with our 0086; 0001: own bundle id io.github.someonevro.heliumpp, data dir
  ~/Library/Application Support/heliumpp, keychain item. Local dry run (pristine minus ours, plus mac patches, plus
  ours) applied cleanly. macos/package_and_test.sh: ad-hoc signed dmg, --version, headless page, window screenshot,
  data-folder check. No sccache, symbol_level=0. Figtree font not bundled on Mac (shortcut noted). FIRST RUN:
  46139983923 (started 11:27Z). NEXT: check it; on failure fix (patch / workflow), commit, push, rerun or resume with
  resume-run + resume-patches. Nobody has a Mac: release would be marked untested on real Macs.
  0.20.2.6 version patch (0176) committed; not released (owner: more changes first). out/Default is 0.20.2.6 with
  0174+0175.
  AUDIT + SPEED (2026-11-27): CI guards added (05f61c9: build stops on non-release args.gn; resume skips patches
  already applied). Measured (Xvfb, software GL, N=3): web sidebar costs +18 ms first window paint, +35 ms first
  idle vs native; while 20 tabs load it uses 1.2% CPU (0.3 s of 25 s). Not worth optimizing. Build already
  official + ThinLTO + PGO (Linux and Windows); after PGO we matched upstream Helium (1.01x). Next lever:
  x86-64-v3 (AVX2) build variant, full rebuild, needs owner OK.

- SESSION 10 (2026-11-21): Windows tester report: native caption buttons stretched into a tall strip (web sidebar moves
  the toolbar to the window bottom, so BrowserFrameViewWin sized them from it). Patch 0141-windows-hide-native-caption-buttons
  hides the native buttons when the web sidebar + vertical tabs are on (sidebar's own dots remain). NOT compiled (Windows-only
  file; first compile = next Windows CI run, ~25 h, needs owner OK). Unverified: window drag on Windows without native
  title bar, snap layouts lost. SAVED STATE before the overhaul: build/saved/0.20.2.3-pre-overhaul (binary + source tar).
  Overhaul planning started (brainstorming); nothing built yet.

  2026-11-22 owner sent a Zephium screenshot: "make it look exactly like this" (layout/style only; no Zephium wordmark/art).
  Owner choices: acrylic ON (0143 reverses 0134), NTP = own wallpaper extremely blurred ("extension of the desktop"), skip
  the "Due today" task chip. Written, NOT compiled yet: 0142 address placeholder stays visible when focused, 0143 acrylic
  back, 0144 sidebar top row = plain icons (toggle | nav | min/max/close, close red on hover; collapsed rail keeps window
  controls stacked), 0145 NTP blur 64px + light-scheme wash. Baseline shots: build/audit/overhaul-baseline/. Windows under
  Wine: scripts/shot_wine.sh (build/winrun); Figtree missing from the Windows package (fonts/ not packaged).
  2026-11-22: 0146 Zephium row metrics + space heading, 0147 NTP search hangs from the top edge + round customize
  button top-right, 0148 address field soft pill (no focus ring in the web sidebar), 0149 acrylic OFF again (owner:
  opaque, tinted by the wallpaper scheme). COMPILED OK (0142-0145, then 0146-0149, link ~17 min each).
  TESTED: test_web_sidebar PASS (1 SKIP), test_ntp PASS. Shots: build/audit/zephium-r1/. Seen: light scheme over a dark
  wallpaper gives a muddy grey page (light wash 22-45% too weak).
  0150 window corners 12 px on all four sides (BrowserFrameViewLinux), 0151 brighter light-mode NTP wash, 0152 browser
  view clipped to the rounded window shape (a rounded layer on BrowserView; inner views painted square corners over the
  frame). Diagnosis: in nested KWin tiled=0 custom=1 compositing=1 shadow=1, so the frame was already rounded on top.
  COMPILED OK; test_web_sidebar + test_ntp PASS; shots build/audit/zephium-r3/ show round corners. NOT checked:
  maximize (corners must go square), Hyprland/GNOME/X11, a performance cost of the extra layer, Windows (DWM rounds).
  0153-look-settings (owner: "current look as default, previous ones as options"): Settings > Appearance now has
  "Classic look" (helium.theme.classic_look, default false: window dots, compact rows, bottom New tab row, NTP search
  in the middle, old address field), "Rounded window corners" (helium.browser.rounded_window_corners, default true,
  Linux/macOS only) and "Acrylic window" again (HeliumNativeFrameAvailable true on Linux; pref default false).
  COMPILED OK; scripts/test_look_settings.py 9/9 PASS; test_web_sidebar, test_ntp, test_performance_toggle PASS.
  Shots build/audit/look-settings/ (default, classic, square). shot_kwin.sh: acrylic default now false, CLASSIC=,
  CORNERS= switches. NOT checked: switching Classic live in an open window (state is pushed; omnibox pill updates on
  next hover/focus), acrylic re-enabled on screen, Windows (0153 compiles there only in CI).
  0154 workspace switcher + footer (default look only), 0155 Figtree in the Windows installer (chrome.release) +
  windows/apply_ours.py copies shared/fonts/figtree to out/Default/fonts + make_packages.py adds fonts/ to the portable
  zip (zip step self-checked on the 0.20.2.3 zip; Wine shows Figtree once fonts/ sits next to chrome.exe).
  PUSHED 2026-11-22 (owner: "commit and start the windows build"): main ff02ae4..1e523c6. Run 44994913055 cancelled for the
  version bump: 0156-version-0.20.2.4 (3028648, pushed). Windows CI run 44995111326 started ~06:46 UTC from scratch
  (old build tree artifact gone), ~25 h, contains 0141-0156. When done: check artifacts (PE, fonts/ in zip), run under scripts/shot_wine.sh, ask before any release.
  Linux 0.20.2.4 compiled (53 min, version bump rebuilt 4562 steps); `helium --version` = Helium++ 0.20.2.4.
  NEW scripts/run_regression.sh [label] (retries a failure once, keeps both results). Full run on 0.20.2.4:
  32/32 PASS first try, build/audit/regression-0156.txt (test_update.sh 455 s; total ~25 min).
  Still to do for the screenshot match: workspace segments with icons, "Space" heading + "+", address pill style (native
  omnibox, C++), footer profile button + "drag a tab to keep it" essentials zone, NTP search pill at card top + gear.

## SESSION 8 (2026-10-26..29) - Windows build released, Chromium 156 upgrade in progress
- WINDOWS CI WORKS (free `windows-2025` runners): fixes were symbol_level=0 (C: filled at 15k/79k steps), build
  tree at a real `D:\helium-windows` (junction broke siso), hand-off zip check, resume from an earlier run's
  artifact (`resume-run` / `resume-patches` inputs), 0111 (tab.cc friend-name clash under clang-cl), 0112
  (chrome_elf.dll links crashpad_win.cc but not version_info.cc: use HELIUM_PRODUCT_VERSION define).
  Run 40696106501 (resumed from 40486777593) finished build-1 + packaging: `heliumpp_0.19.4.7_x64-installer.exe`
  (sha256 573ada1d...cd2c7, 120567808 B) + portable zip. Checked: PE32+ x64, chrome_elf.dll has `heliumpp` path +
  own app GUID {6E7E7927-...} (data in %LOCALAPPDATA%\heliumpp, not Helium's). UPLOADED to release
  v0.19.4.7-alpha (user asked), notes + README (f299b50, e88f680) link it. NOT run on a real Windows PC.
  Artifact download tip: GitHub's blob store is ~160 KB/s per connection; 16 parallel `curl -r` ranges = 1 min.
- CHROMIUM 156 UPGRADE (user approved 2026-10-29; target Helium 0.20.2 = Chromium 156.0.8078.73; in place;
  Linux build allowed overnight; NOT allowed without asking: commit/push): research/helium-linux at 0.20.2.1,
  helium-chromium-pinned at 58261a2, prepare_source.sh pin 58261a2. New `scripts/rebase_patch.sh` (start/finish
  per failing patch). Refreshed by hand: 0010, 0022, 0023, 0029, 0049, 0050, 0058 (rename now regex over its
  files), 0086 + 0092 (context-menu UMA ids now 173/174, max 175), 0108. Six version patches (0065..0109)
  replaced by 0113-version-0.20.2.2 -> next release is 0.20.2.2. All 106 apply (`build/prepare156*.log`).
  Old 155 trees deleted; build/pristine + build/src = 156; args.gn kept (args-155.gn copy), gn gen OK.
  Full compile started 2026-10-29 ~01:00 (`build/compile-156.log`, -k 0, 87395 steps).
  Windows prep (uncommitted): windows-stage.yml pin -> helium-windows 0.20.2.1 (40061d5); its branding
  patch unchanged, Linux-context patches only moved offsets.
- BUILD OK 2026-10-29 05:01: full compile 3h48m+ (one error: 0016's `flex_layout_` gone, the region view is a
  DelegatingLayoutManager + FlexLayoutView `content_area_view_` in 156) + 17m28s link. New 0114-chromium-156-
  sidebar-children: sidebar address bar and workspace dots now live in content_area_view_ (outside it they get
  no bounds). `helium --version` = Helium++ 0.20.2.2 (Chromium 156.0.8078.73).
  REGRESSION (build/reg156/summary.txt): 25/26 PASS; test_isolated_blank reports the known about:blank leak
  (same as 155, by design; the real command opens chrome://new-tab-page, which passes). Xvfb screenshot
  build/shots/v156-main.png: address bar, tabs, workspace dots, footer, NTP all in place.
  NOT verified: real desktop window, KDE/GNOME/Hyprland, DRM, AppImage packaging of 156, Windows build of 156.
- 2026-10-29 later: 0115 wallpaper (KDE leftover containments picked the wrong image; live desktop/activity, slideshow -> accent, XFCE connected monitor, COSMIC etc. ignore leftover WM files, GNOME 47 accent, undecodable file -> accent, Windows reads/watches TranscodedWallpaper); run.sh links desktop config into its private XDG_CONFIG_HOME (that hid the KDE files in dev runs). 0116 acrylic blur via compositor + 55% tint (scripts/shot_kwin.sh = nested KWin screenshots). 0117 one pinned tab no longer a huge square. 0118 workspace per window, addy key saved on Windows/macOS, alias only on the same site. 0119 new folder/history/bookmarks moved from the footer to the right-click menu (title-bar menu + footer). 0120 Windows: Helium's update feed off (WinSparkle is not compiled in our CI anyway: checked 0.19.4.7 chrome.dll). 0121 security-review fixes (key prefixes, alias frame, capped wallpaper read). Project Claude setup: .claude/ (key-protect hook, parser-test hook, /make-patch, /release, security-reviewer agent); scripts/make_patch.sh.
- A wrong "Helium updater" warning was published on README/release notes and corrected the same day (681ce21).
- USER VERIFIED 2026-10-29 on real KDE Plasma 6.8 (Wayland) with scripts/run.sh: "its working" (wallpaper colour, acrylic blur, pinned tile, right-click menu).
- REDESIGN (user: Zen + Zephium, no AI): 0122 contrast polish (saved build build/saved/0.20.2.2-kde-verified = up to 0122),
  0123 native sidebar (workspace segments at top, shield footer, folder wash), 0124 WEB SIDEBAR M1 behind
  `--helium-web-sidebar` (chrome://helium-sidebar.top-chrome; TabStripService + own mojom). Verified in nested KWin:
  renders on glass, live tab list, workspaces, shield panel, light/dark (build/audit/websidebar-both.png). Not run by the user yet.
  Decisions: ARCHITECTURE.md "web-based sidebar"; .claude/CLAUDE.md "Redesign".
- GIT: 37 files staged (0113-0121 + docs + .claude) but NOT committed (commit/push blocked by the auto-mode classifier;
  user must approve or run it). 0122-0124 written after that, unstaged. b72ed7f/681ce21 on GitHub left patches/series
  pointing at deleted version patches until this commit lands.
- REDESIGN PLAN APPROVED 2026-10-29 (stages 0-7, see .claude/CLAUDE.md). STAGE 0 (foundation) done, no browser
  code changed: DESIGN.md (seed), shared/design/tokens.css (all colours from chrome://theme/colors.css) +
  shared/tests/test_tokens.py (3/3 pass), Figtree OFL font in shared/fonts/figtree (Satoshi licence rejected),
  scripts/shot_kwin.sh options SCHEME/MATCH/WIN/OUT/COLLAPSED (dark mode via browser.theme.color_scheme2),
  scripts/shot_matrix.sh. Baseline matrix of the current web sidebar: build/audit/stage0-baseline/sheet.png.
  NEXT: user reviews Stage 0, then Stage 1 (web sidebar to parity: tokens + Figtree wired into the WebUI, drag and
  drop, context menu, essentials/folder editing, collapsed rail, keyboard nav, a11y; then default with native fallback).
- STAGE 1 part A (2026-10-29, user: "make it look like the mock"), web sidebar only (--helium-web-sidebar):
  0125-figtree-ui-font (Satoshi -> Figtree everywhere: native UI + WebUI; compile.sh ships shared/fonts/figtree and
  wipes out/Default/fonts, so Satoshi no longer reaches packages; fetch_fonts.sh is now unused),
  0126-web-sidebar-mock-layout (mock layout: row 1 window dots + sidebar toggle + back/forward/reload, named
  workspace segments with sliding highlight, native omnibox laid over a slot the page reports via mojom
  SetAddressSlot (clipped to the view), essentials tiles, folders, footer, collapsed rail via container query;
  tokens via chrome://resources/css/heliumpp_tokens.css copied from shared/design/tokens.css by compile.sh and
  windows/apply_ours.py; tab list now = one getTabs() + TabStripObservation events applied to a local tree:
  re-fetching on every event left the list stale/"about:blank"),
  0127-dark-glass-adaptive-tint (helium.theme.wallpaper_luma pref; dark acrylic tint 55-80% by wallpaper
  brightness; secondary text was 2.4:1 over a light wallpaper). ink-2 token 80% -> 86%.
  TESTED: scripts/test_web_sidebar.py 14 PASS + 1 SKIP (maximize needs a WM; verified in nested KWin:
  maximized/normal/minimized); regression 25/26 (known isolated_blank); token tests 3/3; contrast of tab text
  measured on all 6 theme x wallpaper shots 4.6-8.7:1. Screens: build/audit/stage1-b/sheet.png.
  Tools: scripts/shot_matrix.sh, shot_kwin.sh SEED/PROBE, shot_probe_workspace.py, shot_probe_maximize.py,
  amend_patch.sh (re-record the last patch).
  NOT done in stage 1: drag and drop, tab right-click menu, essentials/folder editing, arrow-key navigation,
  window drag from the sidebar's top row (web content takes the mouse), back/forward disabled state, address
  field fill colour (stage 2), making the web sidebar the default. Windows: Figtree not packaged (as Satoshi).
- STAGE 3 part A + shield count (2026-10-29, user: "do as you like, I just want it to look like the mock"):
  0128-ntp-mock-wallpaper (new tab page rebuilt to the mock: the user's wallpaper softened behind the page (a
  192 px JPEG data: URL saved in pref helium.theme.wallpaper_thumb at each wallpaper decode, given to the page by
  loadTimeData; profiles decoded before 0128 decode once more), 88 px clock + date, search field with "/" shortcut,
  shortcut row, chips at the foot (time on the web -> per-site popover; focus round -> 25/50 min + sites popover;
  sleeping tabs note as a chip), text tone from wallpaper luma; theme-gradient fallback without a wallpaper.
  Removed from the page: greeting, time-of-day sky, privacy level switch, performance switch (both remain in
  Settings and in the web sidebar's shield panel). customize_buttons.css gained opt-in --ntp-customize-button-*),
  0129-sidebar-blocked-count (web sidebar footer shows uBlock Origin's count for the active tab, read from its
  badge via ExtensionActionDispatcher, e.g. "3 blocked"; level name when uBO is not running).
  TESTED: new scripts/test_ntp.py 11/11 (wallpaper, blur, clock, date, no privacy controls, "/" shortcut, chip
  popover + Escape, query -> search engine, typed URL; external hosts blocked in the test);
  test_web_sidebar.py 16 PASS + 1 SKIP (adds: shield count >= 3 on a page loading 5 ad hosts mapped to the local
  server); test_time_focus.py ALL PASS (now opens the time chip); test_sleeping_tabs.py PASS.
  Full regression (build/audit/regression-stage3.txt): 27/29 first run; test_hibp failed once ("strong" lookup
  not sent) and passed on rerun; test_isolated_blank is the known failure. After 0130: test_ntp (now decodes a
  real test wallpaper via --match-wallpaper), test_web_sidebar, test_hibp PASS.
  Screens: build/audit/stage3-a/sheet.png (NTP matrix), build/audit/stage3-b/sides.png (footer count).
  NOT done: NTP "trackers blocked today" chip (needs a daily total; uBO only exposes the per-tab badge), coloured
  dots for every workspace and the "Today" header from the mock; the very first NTP after a new wallpaper shows
  the theme gradient until the decode finishes.
  0130-review-fixes-thumb-shield (security review of 0128/0129): turning "match wallpaper" off clears the thumbnail
  pref; an empty uBO badge (nothing blocked, incognito without uBO, allowlisted site, count switched off) shows
  the level name instead of a possibly false "0 blocked".
- MOCK POLISH (2026-10-29, user: closer to the mock, fix visual bugs, sidebar less see-through like Zephium,
  faster): 0131-mock-polish-shield-panel: shield panel rebuilt to the mock within the sidebar's width
  ("Protection is on", site, "N blocked on this site" card, "Privacy level" label, 12px segments that never
  overlap, level hint, performance row on one line, light switch knob); omnibox placeholder in the web sidebar
  "Search or enter address" (full "Search DuckDuckGo or type a URL" kept as accessible name; not yet seen on
  screen); acrylic glass evened out as Zephium does (frame/src/styles/axes/material.css, sky.css; MPL-2.0, ideas
  only): tint 88% light, dark 84-92% adaptive (was 74% / 55-80%), wallpaper now only a hint; NTP search and chips
  no longer use backdrop-filter (the wallpaper behind is already blurred). Zephium source for reference:
  build/ref/zephium (shallow clone). Screens: build/audit/stage3-c/.
  BENCH (scripts/bench/window_bench.py, now label=binary[,--flag], N=3, software GL; build/audit/bench-stage3.txt):
  first window paint / first page paint / PSS 10 tabs: pre-redesign 158/306 ms 1109 MB; now native sidebar
  159/309 ms 1117 MB; web sidebar 174/322 ms 1152 MB (one more renderer). test_web_sidebar, test_ntp PASS.
- 0132-performance-mode-plain-ui (user: "disable these heavy looking effects, only in performance mode strictly"):
  in performance mode only: no compositor blur (window paints opaque; switches live via pref observers in
  BrowserWidget + BrowserDesktopWindowTreeHostLinux), new tab page shows the plain theme gradient (no full-page
  blur), web sidebar drops transitions/animations (:host([reduced])). TESTED: test_web_sidebar (+2 checks),
  test_ntp (+1 check), test_performance_toggle PASS; nested KWin shot build/audit/stage3-d/perf.png (opaque).
  NOT verified on screen: acrylic coming back when performance mode is switched off again (same code path).
- 0133-frosted-acrylic (user: 88% glass "feels like normal mode"): tint 80% light / 70-86% dark adaptive (between
  0131's 88/84-92 and 0122's 74/55-80); web sidebar adds a top sheen and a 5-7% fractal-noise grain (static,
  off in performance mode) so the glass reads frosted, not clear. Screens: build/audit/stage3-e/sides.png.
- SAVED build/saved/0.20.2.2-redesign-0133/ (patches 0001-0133, last state WITH acrylic; README.txt has run line).
- 0134-acrylic-off (owner: remove the acrylic glass everywhere for now): HeliumNativeFrameAvailable() false on all
  platforms (opaque window, no blur request, Settings switch hidden), setup page switch removed, sidebar grain/sheen
  removed. Notes and history: designs/acrylic-notes.md. Same patch fixes the setup page's tab layout cards (window
  drawings had shrunk to a sliver). Verified: nested KWin shot build/audit/acrylic-off/ (opaque), setup page
  light/dark build/audit/setup/tablayout.png (new scripts/shot_setup_page.py <Page> <out> [light|dark]).
- AUDIT (2026-10-29, /ponytail-audit): fixed build/{src,pristine}/src/.ours.applied out of sync with patches/series
  (0130 renamed by hand; build/src list lacked 0114) -> prepare_source.sh rerun would have failed; amend_patch.sh
  now dedupes its file list. Checked clean: series vs files, shell syntax, Python names, time-per-site day keys,
  AppImage updater (signature, downgrade, https). Claude Security scan NOT run (needs the owner to start it).
- 0135-web-sidebar-default (owner: "users simply run the app and have the sidebar"): the web sidebar is the
  default; `--helium-native-sidebar` brings back the native one; `--helium-web-sidebar` is now a no-op. Parity gaps
  remain (drag and drop, tab context menu, folder/essentials editing, arrow-key nav, window drag from row 1).
- SECURITY REVIEW (2026-10-29, two security-reviewer runs; owner: fix what was found):
  0136-security-review-fixes: sidebar page refuses to bind when opened as a tab (use-after-free after a tab drag);
  HIBP lookup only with "Warn if passwords are exposed" on and never off the record; isolated tabs no longer write
  favicons/URLs to the Favicons database; isolated downloads blocked/kept out of history also after the tab
  closed (decided from the download's own partition); onboarding setPref limited to the 11 prefs it writes;
  updater flushes before the swap and downloads to a random .new-<n> name (race with a second updater, planted
  symlink); a test-only update key (scripts/test_update_signing.pem, accepted only with --helium-update-target) so
  test_update.sh never signs with the release key (old test-signed files deleted).
  Tooling: key-protection hook matches the key folder too and also watches Grep/Glob/NotebookEdit; CI actions
  pinned to commit SHAs; amend/rename lessons in the audit entry.
  OPEN (need the owner): (a) encrypt the release key with a passphrase (openssl pkey -aes256; owner runs it,
  release_sign.sh will then ask for it); (b) package_appimage.sh: pin the AppImage type2 runtime by sha256 and pass
  --runtime-file, docker --network none (needs a release build to test); (c) windows-stage.yml resume-run should
  only accept runs from main (needs a Windows CI run to test); (d) Bonjourr's optional bookmarks/topSites/search
  permissions are granted without a prompt because it is a component extension (removing them breaks those
  Bonjourr features); (e) updater has no opt-out pref and the signed manifest has no expiry; (f) HIBP still runs
  in isolated tabs (only a 5-hex k-anonymity prefix leaves; no clean hook at that layer).
- 0137-sidebar-isolated-marker (owner: "nothing differentiates isolated tabs"): built; new scripts/test_sidebar_isolated.py
  4/4 PASS, test_web_sidebar PASS; screens build/audit/isolated/marker.png. Full regression after 0136: 28/29
  (only test_isolated_blank, the known about:blank leak; test_update.sh passes with the test key).
  mojom GetIsolatedTabs(); page marks isolated tabs/tiles with a dashed accent outline, a mask icon and a title.
  Owner encrypted the release key with a passphrase (2026-10-29): release signing now needs the owner to run
  release_sign.sh. Full regression after 0136 was running (build/audit/regression-0136.txt, 17/29 done, only
  test_isolated_blank failing = known about:blank leak).
  RELEASED 2026-10-29: commit 9622759 pushed; v0.20.2.2-alpha (Linux AppImage, signed by the owner, signature
  checked against the built-in key, feed shows 0.20.2.2). package_appimage.sh now pins the type2 runtime
  (20251108, sha256) and packages with --network none. Windows CI run 40899399043 started from scratch.
  WINDOWS 0.20.2.2 DONE 2026-10-30: run 40899399043 passed (5 stages, ~25.5 h from scratch); installer
  (sha256 e27f25d8...af95) + portable zip (67a7ef7e...e12b) added to v0.20.2.2-alpha, notes updated, README links
  it. NOT run on a real Windows PC.
  REPO CLEANUP 2026-10-30 (owner): prompt.txt, CLAUDE.md, .claude/, TODO.md, PRODUCT.md (+ designs/*/PRODUCT.md)
  and .impeccable/ removed from ALL history (git filter-branch) and force-pushed with all 8 tags. They stay on
  disk, ignored via .git/info/exclude (local, not published). Pre-rewrite backup:
  build/git-backup/pre-scrub-20261030.bundle. Never `git add` those files again.
  RESUME HERE: (1) next task proposed: about:blank isolation leak (test_isolated_blank);
  (2) onboarding additions (sidebar style, performance mode, match wallpaper) await the owner's OK of the plan;
  (3) open items listed above (resume-run branch check, Bonjourr permissions, updater opt-out, Figtree on
  Windows, web sidebar parity gaps).
- SESSION 9 (2026-11-04): about:blank isolation leak FIXED (patch 0138-isolated-blank-partition).
  Cause (Chromium content/): a SiteInstance with no site yet (about:blank, or GURL() for a noopener popup in
  web_contents_impl.cc) held a default SiteInfo = DEFAULT storage partition. The fixed-partition logic
  (navigation_request.cc ~4705, render_frame_host_manager.cc ~4100) copies the current instance's partition, so the
  first real URL landed in shared storage. Fix: BrowsingInstance keeps the partition of a non-guest fixed-partition
  instance (set in SiteInstanceImpl::CreateForUrlInfo); unassigned SiteInstances use SiteInfo(ctx, that config).
  Guests and normal tabs unchanged.
  TESTED: compile OK (18m40s, 331 steps); test_isolated_blank 3/3 ok (about:blank no longer leaks); full regression
  29/29 PASS (build/audit/regression-0138.txt). Docker was reinstalled by the owner (builder image survived).
  Not yet tested: a noopener about:blank popup the user types into (should be covered by the same fix).
  Owner pasted a priority list (privacy/isolation, reliability, reproducible builds + clean-checkout series check +
  CI regression tests, sidebar UX parity, performance measurements, visual polish): work it in batches of 1-2 with a
  test each, privacy first. Windows 156 already built/released (not run on real Windows).
  New scripts/test_isolated_noopener_blank.py (noopener about:blank popup, then a URL loaded in it): PASS on 0138
  and also on the saved 0122 build, so that path never leaked (Chrome's navigator assigns the site); kept as a guard.
  Note: a tab created by CDP Target.createTarget while an isolated tab is active inherits isolation (0051), tests
  must not use it as the "normal" tab.
  WINDOWS TESTER REPORTS (0.20.2.2): "customize button doesn't work", "resets config every time", "can't click on
  websites". ROOT CAUSE of the clicks (verified on Linux with a temporary log): BrowserView::NonClientHitTest treats
  everything above the toolbar's top as possible title bar; with the web sidebar the toolbar top is the window bottom
  (y=799 in a 799 px window), so the whole page returned HTNOWHERE -> HTCAPTION in BrowserFrameViewWin: on Windows
  every click on a page started a window drag. Linux is unaffected (X11/Wayland deliver clicks to the page's own
  window). Fix = patch 0139-windows-page-clicks: client area starts at min(toolbar top, infobar top, page top);
  measured after the fix: client top 0 (infobar) / 52 (page). The NTP customize button is a page control, so it
  very likely had the same cause. "Resets config" NOT explained: Windows tracked-pref protection only covers
  homepage/startup/search/pinned tabs; likely also clicks (Settings/onboarding are pages) - needs the tester's
  details. NOT verified on Windows: needs a Windows CI run (~25 h, owner approval) and the tester.
  Regression after 0139: 29/30, test_forget_site failed once (example.com tabs never loaded) and PASSED on rerun.
  Audit (2026-11-04): updater signature/sha256/downgrade checks OK; sidebar mojom handler validates input; addy key
  stored only encrypted (os_crypt); CI inputs passed via env, workflow_dispatch only; all rm -rf scripts use set -u.
  SESSION 9 RESUME (2026-11-04 ~17:00 UTC, owner shut down the PC):
  - LINUX 0.20.2.3 RELEASED 2026-11-04: v0.20.2.3-alpha (Latest), AppImage sha256 848462665bbb...795991, latest.json
    signed by the owner (in a real terminal: the `!` prompt has no TTY for the passphrase) and verified against
    kUpdatePublicKey. README: Linux links 0.20.2.3, Windows row warns about the 0.20.2.2 click bug.
  - Windows CI run 41861280404 (0.20.2.3) started 15:46 UTC, ~25 h, runs on GitHub even with the PC off. When done:
    download artifacts, check PE + version, add installer + portable zip with SHA-256 to v0.20.2.3-alpha, README.
    Owner approved adding Windows to the release. Then ask the tester to re-check: clicks on websites, NTP Customize
    button, "resets config" (ask what resets; installer or portable).
  - A background compile was once killed at exactly 10 min with no error (harness limit?); rerun resumed fine.
  Owner considered moving ~/Projects to a SATA SSD, then decided to keep it on the NVMe (2026-11-04).
  COMMITTED 670e16f + pushed (owner OK 2026-11-04). Owner: "once all the bugs are fixed update my github; Windows
  is basically unusable". Version bumped to 0.20.2.3 (patch 0140) so the fixed build is distinguishable; CI run
  41857672647 (still 0.20.2.2) cancelled and restarted with 0140.
  - WINDOWS 0.20.2.3 ADDED 2026-11-06: run 41861280404 passed (5 stages, ~23 h); installer (PE32+, sha256
    2422c2c3...fdcff) + portable zip (b85c97f3...dcfce, contains 0.20.2.3 manifest) uploaded to v0.20.2.3-alpha,
    notes + README updated. NOT run on a real Windows PC; tester still has to re-check the 3 reports.
  NEXT (old, run done): check artifacts, ask the owner before uploading to a release, tester re-checks the 3 reports; then a regression runner script (scripts/run_regression.sh) so the
  29-test loop is one command; then a clean-checkout series check (prepare_source.sh into a fresh dir, apply all).
- NEXT: see SESSION 9 above, then RESUME HERE above. Web sidebar parity still missing: drag and drop (tab_drag_api), tab context menu,
  folder/pinned editing, arrow-key nav, window drag from the top row.

## SESSION 7 (2026-10-25, after v0.19.4.6) - released as v0.19.4.7-alpha
- 0108-split-helium-version: HELIUM_PRODUCT_VERSION moved from version_info_values.h (reached ~everything via
  version_info.h) to helium_version_values.h included only by version_info.cc; GetHeliumVersionNumber() no
  longer constexpr (all callers runtime). Touching chrome/VERSION now rebuilds 1293 steps in 6.5 min (measured)
  instead of ~32k steps / ~1 h. 0109 version 0.19.4.7.
- RELEASE v0.19.4.7-alpha: AppImage sha256 857584e06f003f5d6c138e7d84f26212214ef2f4ce0700596b372d15d4e244e4
  (158783992 bytes), signed latest.json. Before packaging: full 19-suite regression PASS on 0107 code; after the
  version split: test_update 9/9, privacy_mode, ui_font, time_focus PASS. AppImage: --version 0.19.4.7, fonts
  inside byte-identical to the pinned official files, AppRun keeps "$@", Xvfb screenshot shows Satoshi UI.
- NEXT: Windows build on GitHub Actions (user chose it 2026-10-26 over cross-compile/VM; repo is public).
  `.github/workflows/windows.yml` (manual run) checks out helium-windows 11a292e (Helium 0.19.4.1, same
  helium-chromium 832faa7 as Linux), `windows/hook_build_py.py` inserts `windows/apply_ours.py` into its build.py
  after Helium's patches/substitutions/resources: our series + `windows/patches/` + branding/presets/previews/
  Bonjourr. `windows/patches/0001-windows-own-identity.patch`: own data/install dir `%LOCALAPPDATA%\heliumpp`,
  new app/Active Setup GUIDs, toast/elevator CLSIDs, elevator IID, ProgIDs, `heliumpp` URL scheme, sandbox SID,
  `Policies\Heliumpp` (otherwise it would share Helium's profile and registry). Unsigned; Helium's NSIS
  installer skipped (hard-codes imput\Helium); WinSparkle updater stays off (no key). NOT RUN YET: expect patch
  failures (4 of our files have Linux-only context, 3 overlap Helium's Windows patches) and 0024 colour-sync
  compile errors. Satoshi font not packaged on Windows. Output untested until run on a real Windows PC.
- 0099-updater-about-follows-running-update: user saw About stuck on "Updating" (0.19.4.5). Cause: About
  opened while another update ran (5-min background check, or a second About tab) got one UPDATING report
  and nothing after. Now it subscribes to the running update (base::RepeatingCallbackList): live %, final
  status; if the tab running it closes, waiters get "Update stopped ... Open this page again". (0.19.4.6
  already cleared the spinner at the end via 0085's BuildState re-check; no progress, and the closed-tab
  case still hung.) Repro with the real 0.19.4.5 AppImage + GitHub: download/install itself works.
  test_update.sh new "second-tab" case: FAIL before, PASS after; full suite 9/9 PASS.
- 0100: horizontal tabs (tabs/tab.cc) draw the isolated-tab badge + ", isolated tab" a11y name, like
  vertical. SEEN in Xvfb (build/shots/hbadge-top.png, LAYOUT=0 shot_virtual.sh). helium.browser.layout
  default Classic -> Vertical (onboarding already preselected vertical; affects profiles that never set it).
  Vertical default not seen on screen.
- 0101-micro-motion-new-tab: NTP items rise in staggered (transform/opacity only), search focus scale,
  press scale on switches; off with prefers-reduced-motion (performance mode forces it, 0068) and
  data-reduced. Build OK; NOT seen animating.
- Regression after build: privacy_mode, two_profiles, theme, isolated_downloads, performance_mode PASS.
- User approved: Satoshi, acrylic, Zephium ideas b (sky NTP), e (time per site + focus), g (custom shortcuts).
- 0102-satoshi-ui-font: skia::MakeTypefaceFromName loads <exe>/fonts/Satoshi-Variable(Italic).ttf for family
  "Satoshi" (variable wght instance, regular nudged 400->450), PlatformFontSkia uses it as the default UI font
  when present. NEVER registered with fontconfig, so web pages cannot see it. WebUI gets it by @font-face in
  text_defaults_md.css from chrome://resources/fonts/* (shared_resources_data_source request filter reads the
  file on a worker thread; .ttf -> font/ttf); WebUI md font list drops Roboto when Satoshi is used; setup page
  --font = Satoshi first. Files: scripts/fetch_fonts.sh (official Fontshare zip, sha256-pinned TTFs + FFL.txt,
  into build/fonts/satoshi, NOT in git: license forbids repository redistribution); compile.sh copies them to
  out/Default/fonts (so scripts/run.sh has them); package_appimage.sh ships opt/helium/fonts.
  scripts/test_ui_font.py PASS: web page byName/byLocal false + fetch blocked; settings + newtab use Satoshi.
  Probe positive control: an installed font (DejaVu Sans) IS detected. Native UI A/B screenshot shows Satoshi.
- 0103-acrylic-window: Helium's Mac-only "native frame materials" enabled on Linux as "Acrylic window"
  (pref helium.browser.native_frame_materials): surfaces skip backgrounds, OpaqueBrowserFrameView paints the frame
  colour at alpha 0xB8 over edges + client area, BrowserView drops our 0032 solid fill, colour key frame_style
  kGlass (else ThemeChangeOptimization skips the live repaint), BrowserWidget pref observer -> ThemeChanged.
  Settings toggle relabelled "Acrylic window"; setup TabLayout page has an "Acrylic window" switch (setPref).
  VERIFIED in Xvfb + build/tools xcompmgr (Arch pkg, signature checked, not installed) over a striped root:
  see-through tinted sidebar; off = unchanged; live via settingsPrivate; setup switch saves pref.
  NOT done: KDE blur hint (no blur on KDE/GNOME, plain see-through); real Hyprland blur not seen.
- 0104-shortcut-isolated-tab: Helium already has Settings > System > Shortcuts. "New isolated tab"
  (IDS_WILDCARD label) now listed; VERIFIED: assigned Ctrl+Alt+I via the page's handler, pressed in Xvfb,
  an isolated tab (badge) opened.
- 0105-sky-new-tab: sky layer by local time (night/dawn/day/dusk), colours = color-mix of theme accent and page
  background (+ hue-shifted accent for warm horizons), sun/moon on a low arc, CSS star field (twinkle off with
  reduced motion / performance mode), clock + date above the greeting. SEEN at 4 times via CDP timezone
  override (build/shots/sky-grid.png, dark mode).
- 0106-time-per-site-focus-rounds: chrome/browser/helium_time/. 15 s browser-wide ticker (started in
  ChromeBrowserMainParts::PostBrowserStart) adds time to the registrable domain of the focused window's active
  tab; skipped when idle >= 60 s (unless audible), incognito, isolated tabs, Maximum privacy, or
  helium.time.enabled off (Settings > Appearance toggle). helium.time.days keeps 7 local days. Focus rounds:
  helium.focus_round.{sites,until}; NavigationThrottle (primary main frame) returns BLOCK_REQUEST with a
  system-colour "Focus round: <site> opens again at HH:MM" page; starting a round reloads open tabs on shut
  sites. NTP foot: "X on the web today" + top 3 + Reset; "Focus 25 min / 50 min / Sites to shut (n)" with an
  inline site editor (normalised: scheme/path/www stripped). scripts/test_time_focus.py ALL PASS (30 s counted
  on disk, NTP lists it, shut site blocked, other site loads, loads again after Stop). Not tested: Maximum/
  incognito exclusion, idle detection on Wayland (CalculateIdleTime may report 0 there -> counts while focused).
- AUDIT FIXES (user: "fix all of them"):
  1 focus bypass via Back (bfcache restores skip throttles; reproduced): StartFocus flushes every profile tab's
    back-forward cache. 2 0100's default change would flip "Use defaults" users (no saved layout) to vertical
    on update: built-in default back to Classic; Welcome "Use defaults" now calls setTabLayout("vertical")
    (verified: layout 2 after clicking it on a profile without a saved layout). 3 time data now cleared by
    Clear browsing data (history; days from the range start, null = all, ChromeBrowsingDataRemoverDelegate)
    and by Forget this site (helium_time::ForgetSite). 4 error pages (focus page) not counted. 5 counts batched
    in memory, written every 20 ticks / profile or day change / last window closed (AppTerminating) /
    quit+logout (ClosingAllBrowsers; SIGTERM path skips AppTerminating - found by the new test).
    6 test_time_focus: Back case, clear-history case, at-quit write, Maximum records nothing (Back + clear
    FAILED on the old binary, PASS after); test_forget_site checks time data too (not red-checked).
    7 TabView::PaintIsolatedBadge shared by tab.cc and tab_view.cc (0107; seen in both layouts).
    8 scripts/cdp.py: the DevTools websocket client, imported by cdp_about.py + 12 test scripts (-298 lines).
- PREVIOUS pending decisions (now resolved): Satoshi font (ITF FFL 2.0: embedding in own desktop app allowed; no modification/
  subsetting/conversion; must not be offered to third parties as a selectable font, so it must stay out of
  web content and out of the public git repo); acrylic setup option (Linux window is already translucent;
  Chromium's glass frame is Mac-only; blur depends on compositor); Zephium ideas (MPL-2.0, Rust/WebKit,
  not Chromium: only ideas transfer, user wants to approve each before implementation).

## SESSION 6 (2026-10-24, after v0.19.4.5) - released as v0.19.4.6-alpha
- RELEASE v0.19.4.6-alpha (user asked 2026-10-24, published as Latest): 0084-0097 + 0098 version bump (rebuild
  1h00m). AppImage sha256 5a2c8f80b2fd996b13b18ec8e05f2a8b6b82afcde6f1765ccb644d8fe38fe7c5 (158632440 bytes),
  signed latest.json. Regression before packaging: privacy_mode, performance_mode, theme, wallpaper_kde,
  wallpaper_desktops, privacy_flags_profiles, two_profiles, update 8/8, hibp, addy_alias, close_with_download,
  isolated_downloads: all PASS. From the AppImage: --version 0.19.4.6, menu entry + icon written in a fake home,
  AppRun re-exec keeps "$@", only heliumpp-appimage. 0.19.4.5 users should auto-update (not observed).
- User tested 0.19.4.5 on Ubuntu: works; About page reached GitHub ("up to date").
- Menu entry + desktop icon: scripts/appimage_desktop_entry.sh is spliced into AppRun by package_appimage.sh.
  Writes $XDG_DATA_HOME/applications/heliumpp.desktop + icon each launch when changed; ~/Desktop icon first launch only
  (gio trusted flag for GNOME). Tested in fake homes incl. awkward paths (GLib parses Exec back) and icon refresh.
  NOT tested on real Ubuntu/GNOME/KDE. TEST WITH XDG_DATA_HOME SET INSIDE THE FAKE HOME (the shell exports it).
- New logo "Lift" (balloon with a plus, Helium rose #D9435F): designs/logo/kit (+GUIDELINES.md, variants, slides).
  scripts/make_branding.sh renders branding/ (tree layout; PNGs, .icon, svg); prepare_source.sh copies it after patches.
  0084-heliumpp-logo.patch: onboarding uses components/HeliumppLogo.svelte (HeliumServices/HeliumPartner keep Helium's
  logo: those are imput's services). Built (incremental) and seen in Xvfb: setup page, tab favicons, omnibox chip.
  Test AppImage: build/test-desktop/heliumpp-logo-test.AppImage (released 0.19.4.5 file untouched, sha e55ec8c4...).
- Still Helium's: "Helium++ Dev" heading on About; win/mac icons (not built).
- 0085-update-ready-notice: after an install the updater calls BuildState::SetUpdate. chrome_browser_main_linux.cc
  shows a desktop notification "Helium++ update ready" with "Restart now" (chrome::AttemptRestart). UpgradeDetectorImpl
  also observes BuildState (update notifications are compiled out: not chrome-branded) with low/very-low thresholds 0,
  so the app-menu chip shows at once in the horizontal layout (the vertical layout has no menu button).
  Seen in Xvfb (Chromium's own pop-up, no D-Bus); test_update.sh 8/8 PASS. Not seen: native GNOME/KDE notification,
  clicking "Restart now". make_branding.sh now also replaces 3 more asterisk .icon files (notification header).
- Feature batch (user picked 1,2,3,4,5,8,9 from the "stand out" list), order 3,4,8,9,5,1,2:
  3 DONE 0086 "Copy clean link" (link context menu, only when the link has trackers; utm_*/fbclid/gclid/...;
    "si" only on YouTube/Spotify). scripts/test_clean_link.py PASS 5/5 (Xvfb + XTest key "l").
    Navigation stripping already existed: uBO "URL Tracking Protection" list is on by default.
  4 DONE 0087 "Forget this site" (page info): cookies/storage/cache via BrowsingDataRemover filter on the
    registrable domain + history via a HistoryDBTask URL-table walk (remover ignores filters for history and
    would wipe ALL of it; QueryHistory misses HTTPS-upgrade rows). Permissions NOT removed (CONTENT_SETTINGS is
    not filterable: CHECK crash). Tab goes to NTP. scripts/test_forget_site.py PASS 6/6.
  8 DONE 0088 Focus mode (page info switch, YouTube only): isolated-world <style>; pref helium.focus_sites.
    Live YouTube check: related/endscreen/Shorts hidden, player/comments/results kept. test_focus_mode.py PASS 4/4.
    Other sites need login to verify selectors (not done).
  9 DONE 0089 NTP "N sleeping tabs are freeing about X" (TabResourceUsageTabHelper of discarded tabs).
    Current total, not "today". test_sleeping_tabs.py PASS (needs internal_only_uis_enabled for chrome://discards).
  5 DONE 0090 Have I Been Pwned on sign-in (user chose this; Helium force-disables the password manager, see
    disable-password-manager.patch). PasswordManager::ProvisionallySaveForm, when saving is off and not a typing
    fallback, hands the submitted password to HibpSignInCheck -> HibpBulkLeakCheck (factory, no Google account):
    GET api.pwnedpasswords.com/range/<5 hex of SHA-1>, Add-Padding, no cookies; count>0 = leaked -> Chromium's
    "Change your password" dialog. Only kBulkSyncedPasswordsCheck/kSignInCheck initiators; once per password/tab.
    test_hibp.py PASS (fake service) + live check against the real service showed the dialog for password123.
  1 DONE 0091 fingerprint report (user chose per-site report): page_load_metrics observer maps Blink use
    counters (canvas readback, WebGL params/extensions, offline audio/getChannelData, measureText=fonts,
    hardwareConcurrency/deviceMemory) per page incl. frames; subtitle of Helium's "Fingerprinting protection"
    row in page info ("This page read canvas, audio and device details" / "No common fingerprinting calls seen").
    The [HighEntropy] IDL markers and privacy-budget code are removed in this tree, so counters were the seam.
    test_fingerprint_report.py makes screenshots (native UI); live: CreepJS -> canvas, audio, device details.
    Not a uniqueness score (needs population data); "used" APIs can also be ordinary site code.
  2 DONE 0092 addy.io aliases: "Insert throwaway email (addy.io)" in the context menu of text/email inputs.
    First use asks for the API key (dialog), stored OSCryptAsync-encrypted+base64 in helium.addy_key.
    GET account-details (default domain/format; "custom" -> random_words) then POST aliases with
    description "Helium++: <site>"; result replaces the field selection. 401 -> asks for the key again.
    test_addy_alias.py PASS 4/4 (fake app.addy.io). NOT tested: real addy.io account, the 401 path.
  All 7 features from the batch are built. Still unreleased (user: "don't release yet"); patches 0084-0093.
- 0093 audit fixes: addy key saved only when OSCrypt uses the keyring ("v11"; "v10" = built-in fallback key,
  not saved, asked each time); fingerprint report per Page (PageUserData) and kept across bfcache, measureText
  ("fonts") dropped; Forget this site sends every tab of the site to the NTP and NOW ACTUALLY DOES: the
  BrowsingDataRemover only calls back observers registered with AddObserver (release builds skip silently), so
  0087's navigation never ran and the object leaked; HIBP range reuse removed (could miss a leak); empty alias
  description fallback. appimage_desktop_entry.sh: no menu entry for AppImage paths containing "%" (GLib can't).
  "Restart now" + downloads: no change, restart goes through BrowserCloseManager (asks). Tests recalibrated
  (page info rows moved down): forget (205,431), focus (200,526). All feature + regression tests PASS.
- 0094 NTP Performance row centered (grid: switch+title line, descriptions below). 0095: the "Download is in
  progress" close warning is tab-modal (drawn inside the browser window) instead of a separate window-modal
  toplevel: on the user's Hyprland the separate dialog never showed, so closing just did nothing. Works the same
  on any Wayland compositor/X11. scripts/test_close_with_download.py PASS (counts visible X toplevels; red-checked
  with --enable-features=TabModalUsesDesktopWidget -> FAIL). Not yet seen on real Hyprland/KDE/GNOME.
- Whole-repo audit -> 0096 + packaging fix (build 4m09s):
  * Wallpaper sync on more desktops: XFCE (xfce4-desktop.xml), MATE (gsettings org.mate.background), Pantheon
    (GNOME key), and window managers via hyprpaper.conf, sway config, ~/.fehbg, nitrogen (first config naming an
    existing file wins). The parsers existed + were unit-tested since 0061 but were never called. Files/dconf
    watched for live changes. scripts/test_wallpaper_desktops.sh 8/8 PASS (fake homes, gsettings stub).
    Live change on a real XFCE/MATE/sway desktop NOT tested. Still none: Deepin, COSMIC, LXQt, swww.
  * Privacy flags (browser-wide) vs levels (per profile): a new profile's implicit Medium wiped a Maximum profile's
    fingerprinting/referrer flags. Implicit default no longer writes flags; explicit choices keep the strictest
    level of all loaded profiles. scripts/test_privacy_flags_profiles.py: new-profile-alone case FAILED before,
    3/3 PASS after. (Closed-profile limit fixed in 0097.)
  * addy.io: a key with a line break in the middle (paste trims only the ends) hit a CHECK in SetHeader and
    crashed the browser on every use (key was saved first). Now rejected; dialog asks again. Paste path NOT
    tested (test types the key); test_addy_alias.py PASS.
  * package_appimage.sh: upstream AppRun's AppArmor re-exec dropped "$@" (link opened on first launch on Ubuntu
    was lost); now passes them on. Checked on a copy of AppRun (sh -n); no AppImage rebuilt.
  * Regression PASS: privacy_mode, two_profiles, addy_alias, wallpaper_kde, wallpaper_desktops, theme.
- 0097 (build 4m59s): HIBP sign-in check: a password whose lookup failed (offline, HTTP error) stayed marked
  "checked" and was never looked up again in that tab; now unmarked on error. test_hibp.py new "retry after
  error" case PASS (2 lookups). Privacy flags: each profile's level is kept in Local State helium.privacy_levels,
  so explicit Medium in one profile keeps a CLOSED Maximum profile's flags (deleted profiles ignored).
  test_privacy_flags_profiles.py 5/5 PASS; privacy_mode + two_profiles PASS. Neither new case red-checked on the
  old binary (rebuilt before running). Profiles never started with 0097+ are unknown until their first start.

## SESSION 5 (2026-10-24) - released as v0.19.4.4-alpha
- 0077-performance-toggle-and-level-names: Performance mode switch in Settings > Appearance (writes
  helium.performance_mode; a pref observer in helium_privacy_mode.cc does the memory/energy saver,
  spellcheck, motion and wallpaper-sync side effects, so it also works with Bonjourr as new tab page).
  New tab privacy buttons renamed Low/High -> Usability/Maximum to match setup. Setup Bonjourr card text updated.
- Bonjourr is already in chrome://credits (checked in the generated about_credits.html; no change needed).
- Tested: incremental build OK (5m18s); scripts/test_performance_toggle.py PASS (on/off via the Settings
  switch: pref, spellcheck, prefers-reduced-motion on an open page); scripts/test_theme.sh all ok;
  screenshots build/shots/s5 (new tab labels, Settings switch).
- RELEASE v0.19.4.4-alpha (user approved 2026-10-24): 0078 version bump (rebuild ~50 min); AppImage sha256
  a489ff78559c2702ab679fcb90b2e77d55bdafe6797e011ecad1a9972a2041e3 (158669304 bytes), signed latest.json.
  Regression before packaging: performance toggle, privacy, performance, KDE wallpaper, isolated downloads PASS;
  isolated tabs 13/13 on rerun (first run hit the known tab-B flake). From the AppImage: --version 0.19.4.4,
  heliumpp.desktop, only heliumpp-appimage AppArmor name, planted net.imput.helium untouched.
- Release plan agreed with user: fewer AppImages, batch changes. Next release = KDE fixes + newer Chromium
  (security) + updater URL set to the GitHub latest.json.
- 0079-auto-updates (NOT released; 0.19.4.4 still has no update URL): kDefaultManifestUrl =
  https://github.com/someonevro/heliumpp/releases/latest/download/latest.json (GitHub /latest skips
  pre-releases, so RELEASES MUST NOW BE PUBLISHED AS NORMAL "Latest" releases; v0.19.4.4-alpha flipped to Latest
  with user OK). Background check 5 min after start, then every 24 h (StartHeliumAutoUpdate from
  ChromeBrowserMainPartsLinux::PostBrowserStart); only from an AppImage. One update at a time
  (g_update_running); after a background install About shows Relaunch instead of re-downloading.
  Tested: build OK (4m31s); scripts/test_update.sh 7/7 PASS incl. new background case (installed after 5 min,
  About shows "Nearly up to date", AppImage fetched once); real GitHub URL with the default address ->
  "Helium++ is up to date" (redirect + signature OK, dummy target untouched).
  NOT tested: a real AppImage replacing itself on a desktop, Relaunch into the new AppImage.
- AUDIT FIXES (2026-10-24, released in v0.19.4.5-alpha):
  * 0079 updater: destructor frees the shared "update running" flag (closing About mid-download left
    updates stuck until restart). test_update.sh closed-tab case: FAILED before the fix, PASS after (8/8).
  * 0080 privacy levels: settings written once when a level is chosen (helium.privacy_mode_applied), not on
    every start, so the user's own changes survive restarts; choosing the level again resets. test_privacy_mode.sh
    new case FAILED before, PASS after.
  * 0081 CRASH FIX: with 2+ profiles Chromium loads the System Profile for the profile picker; our
    privacy/theme startup code ran on it and segfaulted (null HostContentSettingsMap) -> browser could not
    start once a second profile existed. ProfileImpl now skips IsSystemProfile(). Reproduced with gdb, fixed.
  * 0082 multi-profile: memory/energy saver old values kept by the first profile to turn Performance mode on,
    handed to a profile still using it, restored when the last turns it off; reduced motion stays on while any
    profile has it; wallpaper watcher follows every profile with sync on (was: only the last one opened).
    scripts/test_two_profiles.py PASS (2-profile start + memory saver sequence). Wallpaper part only covered
    by single-profile test_theme.sh.
  * test_isolated_tabs.py: delay now server-side (302 after sleep). The page timer never fired in headless
    background tabs, normal ones too (checked), so it was a test problem, not an isolation bug. 4/4 PASS.
  * prepare_source.sh: records each applied patch in src/.ours.applied (was one stamp -> new patches
    silently skipped). build/pristine migrated; verified by reverting 0082 and rerunning (applied only 0082).
  * Regression on the final build: performance toggle, performance, theme, KDE wallpaper, privacy,
    isolated tabs, isolated downloads, update (8/8), two profiles: all PASS.
  * Release check: after publishing (as Latest, not pre-release), `curl -sL
    https://github.com/someonevro/heliumpp/releases/latest/download/latest.json` must show the new version.
- RELEASE v0.19.4.5-alpha (user approved 2026-10-24, published as Latest): 0079-0082 + 0083 version bump
  (rebuild 56m44s). AppImage sha256 e55ec8c4557250b174bab270b5b7ab7d9a41d520f9b8df45dd66118666f18adf
  (158681592 bytes), signed latest.json. Regression before packaging: all tests PASS incl. update 8/8 and
  two profiles. From the AppImage: --version 0.19.4.5, heliumpp.desktop, only heliumpp-appimage, planted
  net.imput.helium untouched, two profiles start without crash. First release with auto-update; 0.19.4.4
  and older users must download this one by hand.
- Next: user's friend tests 0.19.4.5; user's KDE test (bug list + Wayland/X11 + chrome://gpu).

## SESSION 4 (2026-10-23)
- Git: the project IS a git repo now (`main`, last commit 4009d8f); the "not a git repo" lines above are outdated. Session 4 changes are NOT committed.
- WINDOWED BENCH: `python3 -I scripts/bench/window_bench.py label=binary ...` (private Xvfb :98, software GL, fresh pre-seeded profile + warm-up launch, then N relaunches; Chromium's own Startup.* histograms via DevTools; summed PSS of all browser processes after TABS Wikipedia tabs; env `NO_WALLPAPER=1` turns wallpaper matching off). Baseline = upstream Helium 0.20.1.1 (Chromium 156) in `build/baseline/ex/squashfs-root/opt/helium/helium`.
- RESULTS before 0062 (5 rounds, medians): window first paint ours 252 ms vs upstream 249 (same); new-tab-page first content paint ours 546 vs 428 ms (+118 ms); memory with 10 Wikipedia tabs 1119 vs 1134 MB (one sample each, same). Ours with wallpaper matching OFF: 432 ms = parity, so the cost was the wallpaper theme.
- CAUSE (0062): every launch re-applied the same theme colour twice (startup + a NativeTheme notification ~315 ms later), each apply = 2 ThemeService notifications (ThemeService does not skip unchanged values) and every launch re-read the wallpaper and started an image-decoder process. Patch `0062-theme-skip-unchanged-apply.patch` (helium_theme.cc only): skip Set* calls when the value is already set; remember `helium.theme.last_source` = wallpaper path|size|mtime|accent and skip read+decode when unchanged AND the theme still shows `last_applied_color`. Build OK (4m08s).
- VERIFIED after 0062: new-tab first paint median 445 ms (447/522/428/445/445; was 546), theme applies per relaunch 0 (was 2). `scripts/test_theme.sh` ALL PASS incl. new check "swapped wallpaper applied and kept". The test's 2 old expectations of the removed blue fallback `#20222e` were stale (code comment says that fallback was removed on purpose) and now expect `none` (grayscale).
- NOT verified: real GPU/Wayland window (Xvfb + software GL only), the live-update path on a real desktop wallpaper change after 0062 (only relaunch tested), a wallpaper file rewritten in place within the same millisecond with the same size (would be skipped until the next change). Remaining ~17 ms gap to upstream within noise of 5 rounds, not investigated. Memory: one sample, network-dependent.
- USER REPORT (KDE Plasma, CachyOS, GitHub AppImage v0.19.4.1-alpha): "extremely buggy", no wallpaper sync, and A FRIEND LOST DATA. That AppImage predates 0061 (no KDE support at all), PGO and 0062. The specific visual bugs are still unknown (user sent one video frame; asked for a 1-line-per-bug list + Wayland/X11).
- DATA-LOSS CAUSE: `chrome_paths_linux.cc` used upstream's `~/.config/net.imput.helium`, so Helium++ opened real Helium users' profiles: our privacy modes rewrite cookie/permission/theme settings there ("High" = cookies SESSION_ONLY: all cookies + site data deleted on every close, and that setting stays when the user goes back to real Helium), and an older Chromium (155) opening a Chromium 156 profile can break its databases. Also the AppImage AppRun wrote upstream's `/etc/apparmor.d/helium-appimage` (same file as real Helium's AppImage).
- 0064 OWN PROFILE FOLDER: `~/.config/heliumpp` (cache `~/.cache/heliumpp`, headless `heliumpp-headless`). NO migration from net.imput.helium on purpose (never touch Helium's data). `scripts/package_appimage.sh` now renames the AppArmor profile to `heliumpp-appimage` (fails the build if the rename misses). VERIFIED: fake home with a planted `net.imput.helium` profile: windowed (Xvfb) and headless runs, and from the AppImage, create only `heliumpp*`, planted files byte-identical (sha256). NOT verified: Windows/macOS paths (still upstream's, `MAC_BUNDLE_ID=net.imput.helium`; must change before any Win/Mac build); desktop file is still `helium.desktop` (taskbar may group with real Helium).
- 0063 KDE DEFAULT WALLPAPER + ACCENT: when appletsrc has no `Image=`, follow Plasma's own order (libkworkspace/defaultwallpaper.cpp): kdeglobals `[KDE] LookAndFeelPackage` (default org.kde.breeze.desktop) -> `<data>/plasma/look-and-feel/<id>/contents/defaults` `[Wallpaper] Image=` -> else `Next`, package under `<data>/wallpapers/`. Data dirs = XDG_DATA_HOME + XDG_DATA_DIRS. Accent fallback on KDE: kdeglobals `[General] AccentColor`, else `[Colors:Selection] BackgroundNormal` (user file, then /etc/xdg). kdeglobals is watched for live changes. Skipped: Plasma Style wallpaper step, slideshow / picture-of-the-day plugins. VERIFIED: `scripts/test_wallpaper_parsers.sh` ALL PASS (+10 checks), new `scripts/test_wallpaper_kde.sh` ALL PASS (picked, global-theme default, Next+AccentColor, selection colour), test_theme + test_privacy_mode pass. NOT verified on real KDE.
- 0065 VERSION 0.19.4.2 (`chrome/VERSION` HELIUM_PLATFORM=2; rebuild 1h01m: the version touches ~4700 steps, so bump only with other big rebuilds).
- RELEASE v0.19.4.2-alpha (user approved 2026-10-23): `build/release/heliumpp-0.19.4.2-x86_64.AppImage` sha256 0cbf3bc1ed31a459cc736d5c5435256f90aaaaf22befc3f8a663d747b39e58a1, 157403640 bytes, PGO + 0062-0065, signed `latest.json`. VERIFIED from the AppImage: `--version` 0.19.4.2, AppRun only uses `heliumpp-appimage`, planted net.imput.helium untouched. Old v0.19.4.1-alpha assets backed up in `build/release/old-v0.19.4.1-alpha/` (AppImage sha256 51381d4b...) and withdrawn from GitHub.
- SESSION 4b (2026-10-23, after the 0.19.4.2 release; NOT committed): patches 0066-0072, series = 71 patches.
  * 0066 desktop id `heliumpp.desktop` (GetDesktopName; Wayland app id / X11 class / default-browser now ours, not real Helium's). Packager: `heliumpp.desktop`, `Icon=heliumpp`, `StartupWMClass=heliumpp`, icons renamed (packager checks the rename). AppImage NOT repackaged yet.
  * PRISTINE REPLAY: new `scripts/prepare_source.sh <dest>` (upstream helium-linux shared.sh steps, pinned helium-chromium 832faa7, tarballs hard-linked from build/, per-step stamps, venv PIL) -> `build/pristine/src`. FOUND: `toolbar_view.h` member `location_bar_child_index_` was in no patch (fresh tree would not compile) -> 0067. After 0067-0072: all 147 patched files identical to build/src, and diff -rq of chrome/components/ui/content/base/services shows only build-time files (presets.json copied by compile.sh, i18n strings.ts, vite cache). Fresh tree NOT compiled (would be a 5 h build).
  * UI TOUR TOOL: `scripts/ui_tour.py <out> <scenario>` (private Xvfb :95, XTEST input via ctypes, strips host GDK_SCALE; scenarios main/horizontal/onboarding/perfmotion/hold/clicks; env TOUR_URLS, TOUR_ARGS, TOUR_CLICKS, TOUR_CUSTOM_FRAME=1). `scripts/motion_probe.html` shows live prefers-reduced-motion.
  * BUGS FOUND ON SCREEN + FIXED (0069, 0070): (1) window bar dropped down EMPTY and pushed the page when the window has no own buttons (WM/system title bar) -> auto-hide now requires ShouldShowCaptionButtons(); (2) BrowserView::SetCaptionButtonsOpacity(1.0f) destroyed the reveal layer -> buttons stuck visible over the page (matches the user's KDE photo) -> layer/background re-created, Helium's opacity call defers to the reveal outside zen mode; (3) NTP Performance switch jumped sideways when its text changed -> fixed row width; (4) "Use defaults" in onboarding left NO privacy mode -> empty mode now becomes Medium at startup; (5) onboarding DNS step preselected "system" instead of the recommended Cloudflare (fresh profiles report Chromium's automatic mode as system); (6) onboarding privacy details ran under the fixed Back/Next bar on short windows -> pages scroll, `safe center`, bottom padding. VERIFIED by screenshots: empty bar gone; with `TOUR_CUSTOM_FRAME=1` hover shows min/max/close and hides again; Features/Privacy/DNS pages render; Cloudflare preselected; Use defaults -> Medium. NOT verified on KDE/Wayland.
  * 0068 PERFORMANCE MODE LIGHTER: open pages get prefers-reduced-motion at runtime (NotifyPreferencesChanged on every WebContents), wallpaper/accent sync PAUSED (watchers stopped, no reads/decodes; colours kept; resumes when off), NTP blur off. VERIFIED: motion probe NORMAL -> REDUCE -> NORMAL by clicking the real switch; test_theme "performance mode pauses and resumes sync"; test_performance_mode + test_privacy_mode pass. Not covered: smooth scrolling (only a startup flag), site JS animations that ignore prefers-reduced-motion.
  * 0071/0072 ISOLATED TABS: downloads blocked (FILE_BLOCKED) and kept out of History and out of the in-progress download DB (`shared_proto_db`, content `CreateNewDownloadItemToStart` persist flag by partition domain); password manager saving/filling off. VERIFIED: new `scripts/test_isolated_downloads.py` PASS (normal file saved + URL recorded; isolated file not saved, URL nowhere in the profile; the shared_proto_db leak was found by this test). test_isolated_tabs.py new check P3 (about:blank popup then sent to a URL stays isolated) PASS; 13/13 in 2 reruns (1 earlier run hit the known hidden-tab-B flake). NOT done: clipboard write (Ctrl+C uses the same path; blocking it would break normal copy), password manager not tested (no headless prompt), noopener about:blank popup the user types into (untested).
  * Findings not fixed: Omarchy ships /etc/chromium/policies/managed/{omarchy,color}.json, which we read like any Chromium build ("Managed by your organization", forced BrowserThemeColor fights the wallpaper sync) - consider an own policy dir; onboarding names "Prioritize usability/Medium/Maximum" vs "Low/Medium/High" elsewhere; raw binary's About says "Dev" channel (AppImage sets the channel).
- SESSION 4c (2026-10-23; NOT committed): patches 0073-0075, series = 74 patches.
  * BONJOURR (user request: let the user pick our new tab page or Bonjourr in setup, with previews; say ours follows the wallpaper). Bonjourr 22.3.0 (GPL-3.0, github.com/victrme/Bonjourr, release 2026-07-05, MV3, permission `storage` only) bundled as a COMPONENT extension like uBO (0073: third_party/bonjourr BUILD.gn + generate_file_list.py + README.chromium, grit pak, resource_ids.spec range 2870, allowlist, resource manager, ComponentLoader::AddBonjourr). Loaded only while profile pref `helium.ntp.bonjourr` is true; PrefChangeRegistrar in ComponentLoader loads/unloads it at once (Bonjourr's storage kept). Fixed manifest key `scripts/bonjourr_manifest_key.txt` -> id kdkpldmpiakbalmbjhgokijabaecgbna (private key never kept). Files come from `scripts/fetch_bonjourr.sh <dest>` (zip sha256-pinned, LICENSE.md from the tag, drops identical xx-YY locale copies), also called by prepare_source.sh. PRIVACY CHANGES to upstream, each asserted: colour background instead of photos, weather hidden + its 20-min timer only while shown (upstream polls weather.bonjourr.fr even when hidden), quotes only fetched while on (2 places; upstream fetches while off), supporter banner + announcements off, no welcome tab on install, no goodbye URL. VERIFIED with NetLog: no requests to bonjourr.fr/unsplash/jsdelivr (2 runs). Startup tab and Ctrl+T show Bonjourr with the pref on.
  * 0074 SETUP STEP "Choose your new tab page" (after TabLayout; NewTab.svelte; previews = fan of our page under crimson/blue/green wallpapers + Bonjourr; text says ours follows the wallpaper and that Bonjourr's photos/weather/quotes load from its servers, and Performance mode is only on our page). Saved via existing onboarding setPref("ntp.bonjourr"). Settings > Appearance toggle "Use Bonjourr as the new tab page" (English-only labels on purpose: new grit strings would rebuild ~1 h). VERIFIED by screenshots: step renders with both previews; picking Bonjourr stores helium.ntp.bonjourr=true; Settings toggle shown on; clicking it off -> next Ctrl+T shows our page without restart. Previews: `scripts/make_ntp_previews.sh` -> `shared/ntp-previews/*.webp` (binary, copied by compile.sh).
  * 0075 OWN POLICY FOLDER `/etc/heliumpp/policies` (was /etc/chromium/policies): Omarchy's color.json BrowserThemeColor silently overrode the wallpaper colours (our page stayed teal); now crimson/blue/green apply (screenshots). Side effect: admins' Chromium policies no longer apply to Helium++ (they must use the new folder). Native-messaging hosts still read /etc/chromium/native-messaging-hosts.
  * Fresh tree: 0073-0075 apply; all 162 patched files identical to build/src; third_party/bonjourr identical. NOT verified: Bonjourr in chrome://credits, quotes/weather after the user turns them on (they then refresh only on reload), real KDE.
- RELEASE v0.19.4.3-alpha (user approved 2026-10-23): 0076 version bump (rebuild 54m50s); AppImage sha256 5428177bad5ca3d2e3eacec874867cbd5e8d181a12e5933ceebada16cae022c9 (158673400 bytes), signed latest.json; GitHub digest matches. Checked from the AppImage: --version 0.19.4.3, heliumpp.desktop (Icon/StartupWMClass heliumpp), only heliumpp-appimage AppArmor name, planted net.imput.helium untouched, Bonjourr loads (Ctrl+T screenshot). Regression before packaging: test_theme 7 ok, privacy, performance, KDE, isolated downloads PASS; isolated tabs 13/13 on reruns (one run hit the known tab-B flake). Commit 8fcb374 rebased onto the user's GitHub README edit a404836 (kept).
- NEXT for speed: `chrome://gpu` output from the user's real window (GPU raster / video decode), then the Chromium 156 rebase (needs approval: 62 patches + 5 h build).

## SESSION 3 (2026-10-22)
- 0058 REBRAND: prose "Helium" -> "Helium++" in 53 .grd/.grdp files (chrome/, components/, no android) + BRANDING PRODUCT_FULLNAME. PRODUCT_SHORTNAME, bundle id, paths, URLs unchanged on purpose. Build OK (14m05s); `helium --version` prints "Helium++ 0.19.4.1 (Chromium 155.0.8059.84)". NOT seen on screen (window title, About page, menus, icons/logo still stock Helium art).
- 0059 ONBOARDING FEATURES PAGE: `pages/Features.svelte`, flow Welcome > Features > PrivacyMode > ... Text is hard-coded English. NOT seen on screen; patches 0058/0059 never replayed on a pristine tree.
- LINUX APPIMAGE: `scripts/package_appimage.sh` -> `build/release/heliumpp-0.19.4.1-x86_64.AppImage` (174 MB, stripped). Reuses upstream AppRun/desktop from `research/helium-linux/package`; appimagetool 1.9.0 downloaded to `build/tools` (sha256 checked); squashfs runs in docker image `helium-packager` (`scripts/docker/packager.Dockerfile`; image lives in Docker storage outside the workspace like `chromium-builder`). VERIFIED: `--version` prints Helium++ 0.19.4.1; headless NTP screenshot from the AppImage OK (`build/shots/appimage.png`), run with `APPARMOR_BOOTSTRAPPED=1 APPIMAGE_EXTRACT_AND_RUN=1`. NOT verified: normal launch via FUSE, desktop-menu entry, AppArmor bootstrap path (asks root via pkexec on Ubuntu-like systems), other distros. No `xdg-mime`/`xdg-settings` shipped (not in our out dir). No zsync update info yet (needs a release host). Next: signed `latest.json` + in-browser update check.
- UPDATE SIGNING (step 1 of the Linux update manager): `scripts/release_sign.sh keygen|sign <appimage> <base-url>`. Ed25519 key in `build/keys/update.key` (private, chmod 600, NEVER publish/copy; back it up yourself: if lost, shipped browsers can never trust a new key). Public key hex `build/keys/update.pub.hex` (to be compiled into the browser). `sign` writes `latest.json` {version,url,sha256,size,signature}; signature covers "heliumpp-update-v1\nversion\nsha256\nsize\n" (URL not signed; browser must check the downloaded file against the signed sha256). VERIFIED with openssl: good signature passes, tampered version fails. NOT done: browser side (fetch latest.json from a configurable URL, verify with BoringSSL ED25519_verify, download, check sha256, replace $APPIMAGE atomically, ask for restart; UI in Settings > About). No release host chosen yet; check stays disabled while the URL is unset.
- 0060 LINUX UPDATER (browser side): `chrome/browser/ui/webui/help/helium_appimage_updater.cc`, used by `VersionUpdater::Create` on Linux, so Settings > About shows the existing statuses (checking / updating % / "Nearly up to date! Relaunch" / up to date / failed + message). Flow: GET latest.json (https, or http on localhost) -> Ed25519 verify (BoringSSL, public key compiled in) -> only if version > `GetHeliumVersionNumber()` (no downgrade) -> download to `<AppImage>.new` -> size + sha256 vs SIGNED values -> chmod 755 -> atomic rename over `$APPIMAGE`. Also `upgrade_util.cc`: on Linux relaunch uses `$APPIMAGE` instead of the stale mount path. Disabled (About shows no status) unless `$APPIMAGE` (or `--helium-update-target`) AND a manifest URL are set; `kDefaultManifestUrl` in the .cc is EMPTY until a release host exists (or pass `--helium-update-url`). Updates only run when the user opens Settings > About (no background check). Build OK (3m29s). VERIFIED by `scripts/test_update.sh` (headless + local server + `scripts/cdp_about.py` reading the real About page text): newer -> file replaced, executable, "Nearly up to date! Relaunch Helium++..."; bad signature -> unchanged, "signature is not valid"; oversize tampered file -> unchanged; same-size tampered file -> unchanged, checksum message; older version -> "Helium++ is up to date", unchanged. NOT verified: the Relaunch button actually restarting into the new AppImage (the `$APPIMAGE` relaunch change), a real AppImage swap (tests replace a dummy file), https hosts, flaky networks/resume, progress % display, unwritable folder message, KDE/GNOME UI look. The About page also still shows stock Chromium text/links in places.
- SPEED CHECK (2026-10-22, no code changed): `args.gn` = official release build (`is_official_build=true` -> ThinLTO, no component build, `is_debug=false`, `symbol_level=1`, proprietary codecs, VA-API on) but `chrome_pgo_phase=0` (NO profile-guided optimization). Measured: headless start + load about:blank + dump-dom + exit = 0.26-0.31 s over 6 runs (i5-11400, 12 threads). NOT measured: windowed startup, page-load/JS benchmarks (Speedometer/JetStream), memory, GPU/video. Biggest known remaining lever = PGO (full rebuild, hours; needs Google's profile file, which Helium turned off - reason not yet checked). No runtime flag tuning has been measured, so none applied.
- PGO REBUILD (2026-10-22/23): `args.gn` now `chrome_pgo_phase=2` (profile already in `chrome/build/pgo_profiles/`; upstream Helium releases build with `--pgo`, we had it at 0). Full rebuild 5h00m, OK. NOTE: `args.gn` lives in `build/` (not in patches); `flags.gn` still says 0 - set 2 again after any `gn gen` reset. Old no-PGO binary saved as `build/prev-nopgo/helium` (does NOT run alone, needs its resource files). BENCH: `scripts/bench/run_ab.sh label=binary ...` (headless, software GL, 7 rounds, medians; JS + DOM). Before PGO we were 1.15x slower wall-clock than upstream Helium 0.20.1.1 (Chromium 156, in `build/baseline/`), DOM/layout 1.45x, JSON 1.19x. After PGO: wall 1.01x, DOM 1.01x, JSON 0.98x = parity. NOT measured: real GPU/Wayland rendering, scrolling, UI frame time, windowed startup. User still has not sent `chrome://gpu` output or a bug list. AppImage on GitHub release v0.19.4.1-alpha is still the NON-PGO build; needs repackage + `latest.json` re-sign + re-upload.
- 0061 LINUX WALLPAPER SYNC FOR KDE/GNOME/CINNAMON (2026-10-23): `helium_theme.cc` `LinuxWallpaperPath()` = Omarchy `background` if present, else by `XDG_CURRENT_DESKTOP`: KDE reads `~/.config/plasma-org.kde.plasma.desktop-appletsrc` (`Image=`, wallpaper-package folders resolved to the biggest file in `contents/images`), GNOME runs `gsettings get org.gnome.desktop.background picture-uri[-dark]` (dark key when `color-scheme` is prefer-dark), Cinnamon `org.cinnamon.desktop.background picture-uri`. Live update: one `FilePathWatcher` per source (KDE appletsrc file, `~/.config/dconf/user`, Omarchy dir). Unknown desktops fall back to accent/grayscale. Parsers in `wallpaper_config_parsers.{h,cc}` (std-only; also XFCE/feh/nitrogen/sway/hyprpaper parsers exist but are NOT wired). VERIFIED: `scripts/test_wallpaper_parsers.sh` ALL PASS (22 checks); build OK (3m56s, with PGO). NOT VERIFIED: the new code running at all (no fake-home integration test written yet), real KDE (user will test), real GNOME/Cinnamon (nobody can), wallpaper-package folders, GNOME dynamic .xml wallpapers (fall back to accent), slideshow wallpapers. Default ON (`helium.theme.match_wallpaper` defaults true). NEXT: fake-home integration test (XDG_CURRENT_DESKTOP + XDG_CONFIG_HOME + fake gsettings in PATH), ask user to change KDE wallpaper and report, then repackage AppImage (PGO + wallpaper), re-sign latest.json, replace release asset.
- Note: `scripts/run.sh` takes a profile name FIRST; `--version` there starts a browser. Use `build/src/out/Default/helium --version`. Stray dir `build/profile---version` exists.

## SESSION 2 (2026-10-21) - newest, read before the section below
Patches 0033, 0034 added (series now 0001..0034); last build OK. Snapshot before them: `designs/session2-start/`.
- 0033 window controls: hover-reveal now in horizontal layout too, 320x22 px zone, rounded themed backdrop per button, NO reveal while a side panel is open (the Customize panel's X sits in that corner). User confirmed OK. Not done: red hover tint on close.
- 0034 new tab page (`chrome/browser/resources/new_tab_page` app.html/app.css/app.ts): "Good <Morning|Afternoon|Evening|Night> User!" + "Where to today?", theme-accent glow. Verified by headless screenshot `build/shots/ntp34.png` (light default theme only); user saw it in the real window and likes it.
- Approved mock: `designs/ntp-v2/mock.html`. TODO from it: real search pill (needs real search hookup, do not fake), glass shortcut tiles, wallpaper image behind page (unverified feasibility), privacy-mode chip. Tracker-count chip dropped unless uBO stats are readable.
- 0035 new-tab search field (C++ adds loadTimeData `defaultSearchUrlTemplate` from the default search engine; app.ts `onSearchSubmit_` sends http(s)/dotted-host input straight to the URL, anything else to the template). Renders + autofocuses in headless (`build/shots/ntp35.png`, `ntp36d.png` dark via --force-dark-mode). Submit/navigation NOT tested (needs a real window).
- 0036 glass tile vars in app.css + 0037 (`most_visited.ts` `getBackgroundColorStyle_` returned an inline opaque theme colour that beat the CSS; now a translucent color-mix of `--most-visited-text-color`). VERIFIED in headless dark screenshot `build/shots/ntp37d.png`: tile is translucent. Series now 0001..0037.
- USER REQUESTS (2026-10-21), build in this order, one patch each, test every claim: (1) homepage Low/Medium/High privacy toggle reusing `helium_privacy_mode` (onboarding handler already sets it); (2) first-run DNS choice: 1.1.1.1 default+recommended, 8.8.8.8, system DNS, custom, via Chromium secure DNS (DoH; custom needs a DoH URL, plain-UDP DNS is not possible); say plainly that DNS queries go to that provider; (3) homepage Performance mode toggle (memory/energy saver, tab discard, fewer animations/preload, renderer cap; MEASURE memory before/after, no "lightest possible" claim); (4) general speed outside performance mode (safe prefs, measure); (5) Isolated mode: user decision = "sandbox as much as technology allows": per-tab throwaway in-memory storage partition (no shared cookies/storage/cache/workers/BroadcastChannel), noopener, own process, deny clipboard/file/camera/mic/location/notifications/auto-downloads by default, keep Chromium sandbox. NOT a VM; does not hide IP/DNS/fingerprint; tell user this in the UI text.
- 0038 homepage privacy switch (Low/Medium/High = usability/medium/maximum): mojom `GetPrivacyMode`/`SetPrivacyMode` -> `helium_privacy_mode::GetModeName/SetMode`; UI in app.html/ts/css. Built OK (5m00s). `scripts/test_privacy_mode.sh` still passes. Headless dark screenshot `build/shots/ntp38d.png` shows Medium selected (read back from the stored pref). Click-to-change NOT tested yet (needs real window). Series now 0001..0038. Items (2)-(5) of the request list still open.
- 0039 first-run DNS step (onboarding page `Dns.svelte`, flow Welcome > PrivacyMode > Dns > ...; handler messages `getDns`/`setDns` write local-state `dns_over_https.mode/templates` = same prefs as Settings > Security > Use secure DNS). Choices: Cloudflare `https://1.1.1.1/dns-query` (recommended, default), Google `https://8.8.8.8/dns-query`, system (mode off), custom (https URL or bare IP -> https://<ip>/dns-query, validated in JS and C++). Mode "secure" = no silent fallback. VERIFIED: both IP endpoints answer an RFC 8484 query (curl, HTTP 200). Build OK. NOT verified: the page visually (headless chrome://setup redirected to the NTP), saving/applying, that browsing really uses the chosen DNS.
- 0040 "Recommended" tag on homepage Medium + Settings sub-label (onboarding already had it). 0041 sidebar footer lock button -> menu Low / Medium (Recommended) / High (sets `helium_privacy_mode` mode); footer buttons 28->25 px so 7 fit. Build OK; not seen on screen. Series now 0001..0041.
- 0042 window-controls bar now DROPS DOWN and pushes the page (user request): `OpaqueBrowserFrameViewLayout::extra_top_inset_` (added to `NonClientTopHeight`) is animated 0..32 px by the existing reveal animation in `opaque_browser_frame_view.cc`; frame + non_client_view relayout each step; hot zone (right 320 px, top 22 px, or bar height+12 while open); no push in fullscreen/zen mode/with a side panel open. Build OK (4m16s), headless launch OK (no crash). NOT seen on screen: hover reveal, push animation smoothness, button vertical alignment inside the bar (buttons keep the stock y).
- 0043 tab open/close animation (vertical tabs: `tab_collection_animating_layout_manager.cc`): 200 ms EASE_IN_OUT -> 300 ms FAST_OUT_SLOW_IN. Subjective tuning, build OK, not seen. Opacity fade-in/out already existed.
- 0048 PERFORMANCE MODE, LIGHTER: also forces reduced motion for the whole browser UI (`gfx::Animation::SetPrefersReducedMotionForTesting(true)`, re-applied at startup; off -> `UpdatePrefersReducedMotion()`), GIF/animation policy "once", spellcheck off (previous values saved in `helium.performance_saved` and restored); my reveal bar and tab-select wipe now use `RichAnimationDuration` so they follow it; NTP CSS `#content[data-reduced]` kills transitions. Build OK (3m48s). VERIFIED: `scripts/test_performance_mode.sh` PASS (on: 2 2 5 3, anim once, spell False; off: defaults, allowed, True), privacy test passes. NOT verified: that the UI really stops animating in a real window, any measured saving.
- 0049 ISOLATED TAB SPIKE: SUCCESS. `chrome/browser/ui/helium_isolated/helium_isolated_tabs.{h,cc}`: `OpenIsolatedTab(BrowserWindowInterface*, url)` = `SiteInstance::CreateForFixedStoragePartition` with a unique in-memory `StoragePartitionConfig` (domain "heliumisolated", UUID name) per tab; `PartitionWiper` clears the partition when the tab closes; test hook `--helium-isolated-tabs=url,url` (called from `BrowserView::Show`). VERIFIED by `python3 -I scripts/test_isolated_tabs.py` (local server logs Cookie headers): normal tab N keeps its own cookie; isolated A keeps its cookie across navigation inside A; isolated B and C (reading ~4 s after A and N set cookies) and A's first request see NO cookies. NOT done / unverified: menu entry below Incognito + shortcut (user wants it there), links/window.open/target=_blank from an isolated tab (a related tab may share the partition, or a noopener tab may fall back to the DEFAULT partition = leak), permission denials (clipboard/file/camera/mic/location/notifications), auto-download block, service-worker/cache/localStorage checks (only cookies tested), wipe-on-close not tested, session restore of isolated tabs (must not persist), still NOT a VM and does not hide IP/DNS/fingerprint.
- ISOLATED TABS, steps 1-4 (patches 0050-0054; series now 0001..0054 except removed 0044):
  * 0050 command `IDC_HELIUM_NEW_ISOLATED_TAB` (34990): app-menu item "New isolated tab" right below "New Incognito window" (non-OTR profiles only), shortcut Ctrl+Alt+N, opens about:blank and focuses the address bar. Build OK; menu/shortcut NOT seen or clicked (headless can't).
  * 0051 tabs opened from an isolated tab stay in its container: Navigate (`browser_navigator.cc`, source_site_instance/source_contents), window.open with noopener (`web_contents_impl.cc`, content layer), reference-counted `PartitionWiper` (last tab using the area wipes it; also attached from `TabHelpers::AttachTabHelpers`).
  * 0052 permissions: `PermissionContextBase::GetPermissionStatus` returns DENIED for isolated tabs (geolocation, notifications, camera, microphone, clipboard-read tested).
  * 0053 NO DISK TRACES: found by `scripts/test_isolated_disk.py` that isolated URLs leaked into `Default/History`, `Sessions/*` and `segmentation_platform/ukm_db-wal` (the last also held NORMAL browsing). Fixed: `IsIsolatedWebContents()` in helium_privacy_mode gates `HistoryTabHelper::GetHistoryService`, `SessionServiceBase::TabInserted/BuildCommandsForTab`, `SessionTabHelper::GetDelegate`; `SegmentationPlatform` feature now disabled by default (removes ukm_db for everyone).
  * 0054 test hooks (`--helium-isolated-tabs=[name@]url,..`, `--helium-isolated-close-after=N`, `--helium-isolated-tabs-late=..`).
  VERIFIED (headless, local server): `scripts/test_isolated_tabs.py` (cookies isolated between isolated tabs and from the normal tab; persists across navigation inside the tab; popups with and without noopener stay in the tab's container; permissions prompt in a normal tab vs denied in isolated), `scripts/test_isolated_disk.py` (isolated URL on disk: nowhere; control normal URL found in History/Cache/Sessions), `scripts/test_isolated_wipe.py` (closing the tab deletes its storage; control proves the test can see leftovers). Known flaky: in ~1 of 3 runs of test_isolated_tabs.py the hidden tab B's JS timer never fires (B page loads, `location=` timer does not run) - probably hidden-tab timer throttling, NOT proven, not seen in 5 later runs.
  * 0055 BADGE + RECENTLY CLOSED: `TabView` (vertical tab list incl. pinned tiles) paints an accent dot with a surface-colour ring at the bottom-right of the favicon when `helium_privacy_mode::IsIsolatedWebContents(tab)`, and the accessible name gets ", isolated tab"; `ContentLiveTab::IsInitialBlankNavigation()` reports isolated tabs as blank so TabRestoreService stores no navigations (entry skipped, also in the window-closing path). Build OK (4m27s). `scripts/test_isolated_recent.py`: closed isolated tab URL on disk = nowhere, BUT the normal-tab control never produced a `Sessions/Tabs_*` file in headless, so the recently-closed gate is NOT proven by a before/after test. Badge NOT seen on screen (headless cannot render browser chrome); size/position/colour unverified; horizontal tab strip (HorizontalTabStyle) not touched.
  * 0056/0057 BUG FOUND FROM A USER SCREENSHOT AND FIXED: the menu command opened `about:blank` tabs that were NOT isolated (user saw 8 plain about:blank tabs, no badge). `scripts/test_isolated_blank.py` proved a tab that STARTS on about:blank puts its cookies into the NORMAL storage (a normal tab sent the cookie set in the blank-start tab), while a tab that starts on `chrome://version` or `chrome://new-tab-page` stays isolated. Fix: `IDC_HELIUM_NEW_ISOLATED_TAB` now opens `chrome://new-tab-page/` (homepage with search field + switches); the wiper is attached directly with the known partition config. New test hooks: `--helium-isolated-press-menu=N` runs the real command N times; spec `first|second` navigates the same tab after 2 s. KNOWN HOLE (untested): an isolated tab sitting on about:blank when a URL is loaded (window.open('about:blank') popups, content-layer noopener path with an empty URL) may still fall back to shared storage; popups opened with a URL are tested and fine.
  * VISUAL CHECK TOOL: `scripts/shot_virtual.sh <out.png> [args]` runs the browser in a private Xvfb display (:97) and screenshots ONLY that display (never the real desktop), using the pre-seeded vertical-layout profile `build/profile-virtual`. Seen: badge dot on isolated tabs, none on the normal tab (`build/shots/virtual2.png`, `virtual3.png`, `virtual4.png`).
  (older note) NOT done / unverified: visual badge for isolated tabs [now built, see 0055]; "Recently closed" (tab restore service) may still record isolated tab URLs to disk - NOT tested; favicons/site-engagement/top-sites/downloads: only History/Sessions/Cache/ukm checked, a full disk scan of the profile was only for the marker URL; password manager/autofill may offer to save in isolated tabs (not tested); downloads from isolated tabs land on the real disk and are NOT blocked; clipboard WRITE and file pickers are not blocked; service-worker/localStorage/IndexedDB isolation not separately tested (cookies + same partition mechanism); duplicate tab; isolated tab loading chrome:// pages; collapsed/horizontal layouts. Not a VM; same IP, DNS and fingerprint.
- (superseded by 0049 above) USER REQUEST (2026-10-21): "isolated mode" placed BELOW incognito in the menu: all tabs containerized, separate from everything. Research so far: Chromium assigns storage partitions per SITE (`ContentBrowserClient::GetStoragePartitionConfigForSite`), not per tab; a Browser/window is bound to ONE profile, so "one off-the-record profile per tab" means one window per tab. A true per-tab partition inside one window needs deep content-layer work (custom SiteInstance/StoragePartitionConfig per tab), unproven. Needs a design decision with the user before building. Still NOT a VM.
- 0047 PERFORMANCE MODE (homepage switch under the privacy switch). `helium_privacy_mode.{h,cc}`: `IsPerformanceMode/SetPerformanceMode`; profile prefs `helium.performance_mode` + `helium.performance_saved`; on = LOCAL STATE `performance_tuning.high_efficiency_mode.state=2, .aggressiveness=2 (aggressive), .time_before_discard_in_minutes=5`, `battery_saver_mode.state=3` (energy saver always); off = saved values restored. mojom `Get/SetPerformanceMode`; NTP switch + text. Test flag `--performance-mode=on|off`. VERIFIED: `scripts/test_performance_mode.sh` PASS (on -> 2 2 5 3; off -> defaults 2 1 120 1), privacy test passes, headless dark screenshot `build/shots/ntp48d.png` shows the switch on. NOT verified: clicking the switch in a real window; ANY actual memory/CPU/battery saving (needs a real window with many tabs and >=5 min idle; not measured); that the 5-minute discard value is honoured with aggressive mode (unconfirmed). Not done in this mode: renderer process limit, animation scaling, spellcheck off (need restart or have risk).
- REMOVED (user request 2026-10-21): the sidebar privacy toggle bar (patch 0044 and the C++ half of 0046) was reverted; the address bar is back above the tabs. Full state with the toggle bar is SAVED in `designs/toggle_bar_browser/` (patches 0001-0046, docs, as-built sources, README.txt); the removed 0044 also lives in `build/rev/`. Kept: `0046-ntp-privacy-refresh.patch` (homepage switch re-reads the mode on tab focus/visibility). Source verified byte-identical to the pre-0044 snapshot for the 3 reverted shared files; rebuild OK (8m02s); privacy test passes. The footer lock menu (0041) and homepage switch (0038) remain. To restore the toggle bar: copy `designs/toggle_bar_browser/src/` over `build/src/` and put 0044/0046 back in `patches/series`.
- (history, now reverted) 0046 sync + single switch: sidebar `PrivacyToggleView` now follows `helium.privacy_mode` via PrefChangeRegistrar (guarded against its own writes) and re-reads whenever shown; homepage test now also uses `search::IsNTPOrRelatedURL`; the sidebar switch FADES OUT + slides up 180 ms (guard flag `toggle_wanted_`) instead of vanishing; NTP page re-reads the mode on `visibilitychange`/`focus` (listeners removed on disconnect). Build OK (5m23s). NOT verified on screen: that the two switches never show together and that they stay in sync (user must test). If two still show: the homepage detection (`UpdatePrivacyToggle`) is the first suspect.
- 0045 FIX: `helium_privacy_mode.cc` wrote `background_mode.enabled` (a LOCAL STATE pref) to the profile prefs -> "NOTREACHED ... unregistered pref: background_mode.enabled" on every mode change/startup, and the setting was never enforced. Now written to `g_browser_process->local_state()`. VERIFIED: error count 0 in a headless start with `--privacy-mode=medium`, Local State contains `background_mode: {enabled: false}`, test_privacy_mode passes. Not yet checked: the other terminal lines the user pasted: crashpad "tag not found" (harmless, crash reporter), mime.cache (harmless), and ONE "CompositorAnimationObserver is active for too long (87.6s) ... browser_animation_controller.cc:154" on a first run, cause unknown (possibly one of the new animations); ask the user if it repeats.
- 0044 (user chose option 1): sidebar address bar REPLACED by the Low/Medium/High toggle (`PrivacyToggleView`, `views/frame/privacy_toggle_view.{h,cc}`, hosted by `VerticalTabStripRegionView`). Toggle shows on every page except chrome://newtab / new-tab-page (fades+slides in 240 ms; selection pill slides 200 ms; caption under it: "Recommended" for Medium; tooltips; arrow keys). Address bar is hidden and reappears only while focused: `LocationBarView::FocusLocation` runs a callback -> region reveals the bar, `RevealFocusListener` hides it when focus leaves (null focus ignored). URL/lock are NOT visible on normal pages (user accepted this security trade-off; Ctrl+L shows them). ToolbarView::Update calls `UpdatePrivacyToggle(tab)`. Build OK (5m16s), headless launch OK, test_privacy_mode passes. NOT seen on screen: toggle look, animations, Ctrl+L reveal/hide, collapsed sidebar, horizontal layout (unchanged, still shows address bar).
- Next (old list, search + tiles partly done):  then tab pills/sidebar spacing, menus/popups, settings pages restyle.
- Headless NTP screenshot recipe: `scripts/run.sh <profile> --headless=new --no-sandbox --disable-gpu --window-size=1200,800 --virtual-time-budget=6000 --screenshot=$PWD/build/shots/x.png chrome://new-tab-page`.

## HANDOFF (read this first) - end of session 2026-10-20
**State:** working Linux desktop browser (Helium, Chromium 155.0.8059.84) built from `build/src` plus our patch series `patches/0001..0032` (order in `patches/series`). Last build OK (patch 0032). Not a git repo, nothing committed or published. Snapshots: `designs/glass-v1/` (patches 0001-0027), `designs/session1-end/` (patches 0001-0032 + status + zen-like mock). Interactive design mock the user approved: `designs/zen-like/mock.html`. Product record: `PRODUCT.md`.
**Run:** `cd ~/Projects/browser && scripts/run.sh <profile>` (e.g. `mytest`). Rebuild after source edits: `scripts/compile.sh` (Docker, 3-5 min incremental). Tests: `python3 -I -m unittest discover -s shared/tests`, `scripts/test_privacy_mode.sh`, `scripts/test_theme.sh`, `scripts/test_adblock.sh`.
**Workflow for a change:** snapshot the files into `build/snap/baseN/`, edit `build/src`, `diff -ru` into `patches/NNNN-*.patch` (+ line in `patches/series`), dry-run it against the snapshot, `scripts/compile.sh`, test. Do NOT `pkill -f` with a profile name (kills the shell). Do NOT screenshot the whole desktop (privacy); ask the user for a cropped capture.
**What the browser has now (UI):** three privacy modes chosen at first run; vertical-tab sidebar with address pill (back/forward/reload inside it); floating rounded page card with the frame colour behind it (0032); essentials tiles = pinned tabs as 4 square tiles (0029); folders = tab groups with small-caps labels (0023); tab selection wipe animation (0023); workspaces as dots + "+" (Ctrl+Alt+Left/Right, right-click to delete) (0020/0021); footer icons incl. new-folder; vertical OR horizontal tabs and compact (hover-reveal) sidebar are Helium's existing first-run options.
**Theme (important, user cares a lot):** ONE colour from the wallpaper becomes the whole theme (0030). Source order: strongest real hue of the wallpaper -> desktop accent (Omarchy colors.toml, Windows DWM accent, macOS accent) -> neutral grayscale theme (neutral seeds use grayscale because Material tonal-spot turns gray BLUE). Re-applies live when Omarchy changes theme/wallpaper (file watcher + NativeTheme, 150 ms debounce, 0031). Keep decode cap 4 MB (a 512 KB cap broke nothing proven but was reverted). VERIFIED headless on all wallpapers of the current Omarchy theme `city-783` (reds; 3 `.mp4` wallpapers cannot be decoded and fall back to the theme accent). The earlier two-colour fade, glass gradient and desktop-background frame recolour were REMOVED at the user's request (patches 0022/0024-0028 history stays in the series; 0030 undoes the visuals).
**Known gaps/risks:** (1) the 32-patch series has NEVER been replayed on a pristine tree; (2) Windows/macOS colour-sync code (0024) never compiled; (3) only Omarchy is detected on Linux: GNOME/KDE/etc. need `org.freedesktop.appearance accent-color` + wallpaper lookup, and there is no visible Settings toggle for colour sync; (4) most of the new look was never seen by me (I only see user screenshots); (5) horizontal-tab layout not restyled/checked; (6) no workspace rename, no workspace name label; (7) video wallpapers fall back to the accent; (8) Widevine/DRM, telemetry audit, packaging, Android/iOS untouched; (9) CLAUDE.md still says six presets (superseded by the 3-mode decision).
**Next (user wants to keep improving the look, "100% sure we can make it look better"):** ask the user for a cropped screenshot of the current window and what bothers them most. Candidates: horizontal layout restyle, custom new tab page, address bar domain-only, workspace name label + rename, softer/bigger tab pills and spacing, popups/menus restyle, Settings toggle for colour sync + GNOME/KDE detection, light-wallpaper contrast check.

---
History (oldest first; newest updates are at the end of this file):

**Phase:** 1 — Research (in progress). No code, no builds, no files outside workspace. Not a git repo (no commits made).

**Done:** cloned Helium patches+uBO fork, verified MV2/uBO/Widevine approach (see ARCHITECTURE.md); workspace/resource check (12 cores, 15 GB RAM, 655 GB free); first-pass research; ARCHITECTURE.md with proposed architecture; TODO.md; PLATFORM_SUPPORT.md.

**Tested/verified:** machine resources; Helium patch contents read (MV2 patch, uBO component patches, flags.gn, component allow-list). Nothing built or run; no browser behaviour verified.

**Approved architecture (2026-10-19):** ungoogled-chromium patch-set fork (Helium-style) on desktop; uBO as component + MV2 patch; WKWebView on iOS; Chromium Android later; no Widevine bundling.

**Blockers/risks:** MV2 patch is small on Chromium 155 but breaks if upstream deletes MV2 runtime; Widevine legality; 15 GB RAM tight for Chromium link; build deps need system packages/Docker (needs permission).

**Preset schema:** `shared/presets.json` + `shared/tests/test_presets.py`; 7 tests pass (`python3 -I shared/tests/test_presets.py`). Values are drafts; nothing enforces them yet. Spec ambiguity: "five levels + ad-block-only" but only four levels named (see TODO.md).

**Preset map:** ARCHITECTURE.md "Preset enforcement map" written from Helium patches (source-verified rows vs memory-based rows marked). Key finding: Helium disables Safe Browsing, so malicious-domain protection must come from uBO lists; fingerprinting/referrer settings need restart.

**Next task:** (1) user answers preset-count question (TODO.md); (2) permission gate for build deps/Docker + estimate (check current Chromium build docs first); (3) meanwhile verify memory-based prefs once Chromium source is available.

**Resources (read-only check 2026-10-19):** i5-11400 6c/12t, 15 GB RAM + 30 GB swap/zram, 655 GB free. Present: clang, node, python3, docker, zstd, git. Missing: ninja, gn, ccache. Tarball `chromium-155.0.8059.84-base.tar.zst` = 1.96 GB (HEAD request only; not downloaded). Awaiting user approval for download/build.

## HANDOFF (2026-10-19) — user will download/set up build themselves
- `research/helium-linux` cloned (untrusted). Build route = `scripts/docker-build.sh` (Debian trixie image, deps in `docker/build.Dockerfile`; host needs only docker, git). It downloads two tarballs itself: `chromium-155.0.8059.84-base.tar.zst` (1.96 GB) and `chromium-155.0.8059.84-linux-x64.tar.zst` (bundled toolchain; size unchecked), from tarballs.imput.net, hashes from github imputnet/chromium-tarballs.
- CAVEAT: Docker image/layers live in Docker's storage (/var/lib/docker, outside workspace) — needs user's explicit OK per CLAUDE.md §3. Build tree itself must be inside `~/Projects/browser/build/`.
- Host ninja/gn not needed on Docker route.
- On resume: inspect `build/` contents and `docker images`, don't redownload.

## Update (2026-10-19, later)
- User downloaded both tarballs into `build/`. VERIFIED: sizes match server content-length (1963618899 / 1198797337), sha256 match `.hashes` files, `zstd -t` OK. Not yet extracted.
- Preset display order set in `shared/presets.json` (`order`), tested.
- BLOCKER: `docker images` -> permission denied (user `someone` is in group `wheel`, not `docker`). Need user to fix (add to docker group = system change, needs their approval/sudo) or use rootless alternative.

## Update (2026-10-19, build prep) — VERIFIED
- `docker images` works without sudo (user in docker group). Docker image NOT built yet (writes to /var/lib/docker, outside workspace; needs explicit OK).
- Source tree: `build/src` = both tarballs extracted (base, then linux-x64 overlay, strip 1 dir) + `deps.ini` archives (uBlock Origin 1.75.0, onboarding, nonfree search-engines data; cache in `build/download_cache`).
- Used helium-chromium pinned commit `832faa7` (what helium-linux pins) via worktree `research/helium-chromium-pinned/`. The `research/helium-chromium` clone at `ee1755c` is NOT the pinned one.
- Pruning + full patch series (346 helium + 7 helium-linux) applied cleanly, no rejects (`build/patch2.log`). Patch 162 (ublock-setup-sources) needs the deps.ini uBlock archive unpacked first.
- Then run on host (no Docker): domain substitution, name substitution, i18n, version, resources, args.gn, `./buildtools/linux64/gn gen out/Default --fail-on-unused-args` -> "Made 35690 targets from 5018 files" (`build/prep.log`, `build/prep2.log`). Stamps `.downloaded/.patched/.domsub` written in `build/src`.
- Pillow needed for resource scripts: installed in project-local venv `build/venv`.
- NOT done: compile (needs separate approval), Docker image build, any runtime test.
- Next task: user approves compile. Then decide host vs Docker build (host lacks ninja; Docker route needs /var/lib/docker OK), estimate time/disk, run.
- Docker image `chromium-builder:trixie-slim` built 2026-10-19 with user OK (2.67 GB disk in /var/lib/docker; remove with `docker rmi`). Log: `build/docker-image.log`. Next: compile estimate + approval; run only ninja in container (not scripts/build.sh, its substitution steps are not idempotent).
- `scripts/compile.sh [-j N]` written (NOT run): docker run, mounts `build/` at /work, autoninja `chrome chromedriver`, default -j 8, HOME=build/home. Awaiting user approval to start. Estimate: ~60-100 GB out/, ~10-25 h (official build, 6c/12t, 15 GB RAM + swap); unverified, refine from first progress rate.

## Update (2026-10-20) — FIRST FULL BUILD SUCCEEDED (build only; binary NOT yet run)
- `scripts/compile.sh` (Docker, -j 8, 8 GB RAM cap + 12 GB swap) -> "Build Succeeded: 57134 steps" in 5h40m. Log: `build/compile.log`. Output `build/src/out/Default` = 23 GB; binary is `helium` (1.5 GB, renamed from chrome by Helium patch) + `chromedriver`.
- Fix needed on first attempt: `build/` must be mounted in the container at its HOST path (gn gen ran on host and baked absolute paths; ublock generate_file_list failed otherwise). Now in compile.sh.
- Docker cannot remove a memory limit on a running container (0 = unchanged); set a cap via `docker update` or in compile.sh.
- NOT verified: that `helium` launches, loads sites, uBO loads, Widevine, any privacy behavior, GPU/VAAPI. Not packaged.
- Next task: launch `out/Default/helium` with a project-local `--user-data-dir` (inside `build/`) and check it starts, loads a page, and uBO component is present. Then verify memory-based preset prefs against the source (TODO.md).

## Update (2026-10-20, first launch) — headless smoke test PASSED
- Run on host (Arch, no Docker), env `XDG_CONFIG_HOME=build/xdg/config XDG_CACHE_HOME=build/xdg/cache`, profile `build/profile-test`:
  - `helium --version` -> `Helium 0.19.4.1 (Chromium 155.0.8059.84)`.
  - `helium --headless=new --user-data-dir=... --no-first-run --dump-dom https://example.com` -> DOM with `<title>Example Domain</title>` (real HTTPS load works).
  - Profile `Preferences` lists uBlock Origin (id blockjmkbacgjkknlgpkjjiijinjdanf, location 5 = component) as a built-in extension.
  - Log shows Helium blocks its own service URLs (`helium-services-are-disabled.qjz9zk`) -> spellcheck dictionary and bangs fetch fail by design.
- NOT verified: GUI window/UI, sandbox status, uBO actually blocking requests, Widevine/DRM, VAAPI, onboarding, preset prefs, network audit. 
- Next task: GUI launch (needs user at screen) or scripted check via chromedriver; then verify uBO blocking against a test page and the preset enforcement map.
- GUI launch VERIFIED by user (2026-10-20): `helium --user-data-dir=build/profile-test` opens a window showing Helium's stock setup/onboarding page. This is upstream Helium onboarding, NOT our six-preset onboarding (not yet implemented).
- User-verified: `chrome://version` = Helium 0.19.4.1 (Official Build) (x86_64), Chromium 155.0.8059.84; uBlock Origin running. State = stock Helium, none of our own work (presets, onboarding, our branding) is in it yet.

## Update (2026-10-20, plan change) — 3 modes
- User replaced six presets with three modes (usability / medium [recommended] / maximum), all with uBO at defaults; cookies persist in usability+medium, session-only in maximum; chooser must show what each mode does; Zen-like look. `shared/presets.json` v2 + tests (9 OK) done; details in ARCHITECTURE.md "Decision log". CLAUDE.md §9/§10/§21 still say six presets: superseded by this decision (CLAUDE.md not edited, user may want it updated).
- Next task: find how Helium stores flag choices (`browser.enabled_labs_experiments` in Local State?) to design PresetApplier; then first own patch + incremental rebuild timing.
- Researched flag storage (ARCHITECTURE.md "How flag choices are stored"). Key finding: Helium noise features are already ENABLED by default, so "fingerprinting: off" in presets.json would need actively disabling them; reconsider usability=basic. Referrer + client-hints removal are off by default.
- Next task: decide usability fingerprinting level (default: keep Helium's basic), confirm `@N` meaning in flags_state.cc, then first own patch + incremental rebuild timing.
- Usability fingerprinting = basic (user decision). Flag entry format confirmed from source (`name@0|1|2`). Next task: first own patch (separate patch dir in project) + timed incremental rebuild (ask before starting the build).
- Own patch series started: `patches/series` + `patches/0001-dev-product-name.patch` (IDS_PRODUCT_NAME "Helium" -> "Helium Dev" in chrome/app/chromium_strings.grd, official-build branch). Dry-run applies cleanly to build/src; NOT yet applied, NOT yet built. Apply with `patch -p1 -d build/src < patches/0001-dev-product-name.patch`, then `scripts/compile.sh` (memory-capped) and time it. Expected 10-30 min (mostly the final `helium` link); unmeasured.
- FIRST OWN PATCH BUILT (2026-10-20): `patches/0001-dev-product-name.patch` applied to build/src; `scripts/compile.sh` incremental rebuild = **17 s wall (222 steps)**, "Build Succeeded". Only `locales/en-US.pak` was rewritten (contains "Helium Dev", checked with `strings`); the `helium` binary was NOT relinked (string-only change). Not yet seen in the GUI. Code changes (.cc) will cost more (compile + relink, unmeasured).
- Next task: user relaunches helium, confirms "Helium Dev" in chrome://version/About; then measure a C++ change (e.g. a pref default) for the real edit-build cycle, then start PresetApplier.
- VERIFIED by user (2026-10-20): chrome://version shows "Helium Dev 0.19.4.1 (Official Build) (x86_64)". Own patch workflow end-to-end works (patch -> 17 s incremental build -> visible in GUI). Fresh-profile launch (`--user-data-dir=build/profile-fresh`) re-shows the setup page; `profile-test` keeps its completed setup.
- `patches/0002-privacy-mode-cookies.patch` created and ALREADY applied in build/src (edited in place; round-trip against pristine copies verified): new `chrome/browser/helium_privacy_mode/`, BUILD.gn sources, hook in `ProfileImpl::OnLocaleReady` after CreateBrowserContextServices. `--privacy-mode=usability|medium|maximum` sets cookie_controls_mode (usability=IncognitoOnly, others=BlockThirdParty) and default cookies setting (maximum=SESSION_ONLY, else ALLOW). Not compiled yet; no pref persistence/UI yet (slice 1).
- C++ CHANGE BUILT + TESTED (2026-10-20): patches/0002 compiled, incremental build **3m46s (4 steps, includes relink)**. `scripts/test_privacy_mode.sh` (headless, fresh profiles) PASSES: usability -> cookie_controls_mode 2, medium -> 1, maximum -> 1 + default cookies setting 4 (SESSION_ONLY); unknown value is ignored with a warning. Verified only that the PREFS are written; actual behavior (cookies deleted on close, third-party blocked on a real page) not yet tested; no persistence/UI/chooser yet; only cookies covered.
- Next task: behavioral cookie test (local test server: set cookie, restart, check), then add remaining settings (referrer/fingerprinting flags, permissions, webrtc, https, background, prefetch), persist the chosen mode in a pref, then the chooser page.
- USER-VERIFIED (2026-10-20), maximum mode: chrome://settings/cookies shows "Block third-party cookies"; logged into WhatsApp Web, next launch was logged out (session-only deletion works for cookies + site data). NOT yet checked: medium/usability keep the login across restarts.
- USER-VERIFIED (2026-10-20): medium mode keeps cookies/login across restarts (WhatsApp Web). Cookie rule fully verified for medium + maximum by hand; usability not hand-tested (prefs verified headless). Slice 1 done.
- Next task: slice 2 of PresetApplier: persist chosen mode in a pref (so --privacy-mode is not required), then add remaining settings (see ARCHITECTURE.md), then chooser page.
- SLICE 2 BUILT + TESTED (2026-10-20): `patches/0003-privacy-mode-persist-and-settings.patch` (first compile failed on wrong enum names MEDIA_STREAM_* -> MEDIASTREAM_*; fixed, patch regenerated). Incremental build 3m45s. New pref `helium.privacy_mode` (""=nothing enforced) set by `--privacy-mode=` and re-applied at every profile start (manual changes to these settings reset on restart). Per mode it now enforces: cookie controls + default cookies, `webrtc.ip_handling_policy` (default / default_public_interface_only / disable_non_proxied_udp), HTTPS-First balanced + HTTPS-Only (maximum), quiet notification UI (medium) / BLOCK geolocation+notifications+mic+camera (maximum), network prediction disabled, background mode off. `scripts/test_privacy_mode.sh` PASSES: per-mode prefs, persistence across restart without the switch, and reset when switching maximum -> usability. Verified at prefs level only; not behavior-tested in a window.
- NOT done: referrer + fingerprinting (feature flags -> restart), storage_partitioning (likely no extra control), site exceptions, chooser page/onboarding, default mode for new profiles (pref is empty until chosen).
- Known quirks: background mode and prefetch are already off by default in this build (setting them is a no-op safeguard); maximum's WebRTC disable_non_proxied_udp may break calls without a proxy.
- Next task: chooser page + first-run default, or the flag-based settings (referrer/fingerprinting).
- CHOOSER PAGE BUILT (2026-10-20, NOT yet seen in GUI): `patches/0004-privacy-mode-chooser.patch` adds a "PrivacyMode" step (after Welcome) to Helium's Svelte onboarding: three selectable cards (Medium badged Recommended, preselected) + a "What <mode> does" list from `shared/presets.json` (copy at `components/helium_onboarding/src/lib/presets.json`, test `test_chooser_copy_matches_shared_data` keeps them in sync; 10 tests OK). Next button calls new `setPrivacyMode` chrome.send handler -> `helium_privacy_mode::SetMode` (validates, stores `helium.privacy_mode`, applies). Strings are English-only (not in Helium's i18n grdp). Next-button advances even if the call fails (existing Helium behavior, error swallowed). Build 3m51s OK.
- Try it: fresh profile -> `helium --user-data-dir=$PWD/profile-chooser` (no --privacy-mode), click through Welcome -> chooser. Then confirm `helium.privacy_mode` in that profile's Preferences.
- BUILD QUIRK: the onboarding vite action lists the directory `components/helium_onboarding/src` as input, so editing files in subfolders does NOT trigger a rebuild. After changing onboarding source run `touch build/src/components/helium_onboarding/src` before `scripts/compile.sh` (first build after 0004 silently skipped vite; 2nd build with touch, 3m27s, bundle now contains "Choose your privacy level").
- USER-VERIFIED (2026-10-20): chooser page shows on a fresh profile (after Welcome), works ("like a charm"). Not yet checked by user/test: that the saved mode matches `chrome://settings/cookies` after finishing setup. Caveat: profiles that already completed setup never show it again (use a new --user-data-dir).
- Next task: fingerprinting + referrer (feature flags via browser.enabled_labs_experiments), per the plan.
- FLAGS BUILT + TESTED (2026-10-20): `patches/0005-privacy-mode-flags.patch` (first compile failed on missing base/containers/contains.h -> std::ranges::find). Maximum writes `fingerprinting-client-rects-noise`, `fingerprinting-canvas-measuretext-noise`, `remove-client-hints@1`, `reduced-system-info@1`, `remove-cross-origin-referrers@1` into Local State `browser.enabled_labs_experiments`; usability/medium remove them. User's other flags are preserved. Basic fingerprinting and trim-cross-origin referrer need no flag (Helium noise already on; Chromium default policy). Flags are BROWSER-WIDE (Local State): last mode applied wins; take effect after restart. SetMode returns restart_required; Finish page shows a restart note when true. `scripts/test_privacy_mode.sh` passes (prefs, persistence, reset, flag set, other-flags preserved).
- BEHAVIOR VERIFIED headless: `navigator.hardwareConcurrency` on 12-core machine: usability -> 10 then 8 (Helium noise, random), maximum -> 10 before restart, **2 after restart** (reduced-system-info active). Referrer removal and client-hints not behavior-tested.
- `scripts/compile.sh` now copies shared/presets.json into build/src (touching the vite input dir if changed); 0004 no longer ships a copy.
- presets.json texts fixed: referrer 'trim_cross_origin' = Chromium default (no restart); 'origin_only_cross_origin' value is unused and equals the default.
- Open: referrer behavior test; hand-test chooser flow end-to-end incl. Finish restart note; later: settings entry to change mode, per-site exceptions, Zen-style UI.
- SETTINGS ENTRY BUILT (2026-10-20, GUI not yet checked): `patches/0006-privacy-level-setting.patch` adds a "Privacy level" row to chrome://settings/privacy (plain English label, not i18n) that opens `chrome://setup/#privacy-mode`: the onboarding app in standalone mode (only the chooser + Save button, preselects the stored mode via new `getPrivacyMode` handler, shows "Saved." / restart note). Build 3m50s OK; bundles contain the new code; regression test script still passes.
- Try: any profile -> chrome://settings/privacy -> "Privacy level" -> pick -> Save -> check stored pref/cookies page.
- TAB LAYOUT STEP BUILT (2026-10-20, GUI not yet checked): finding — Helium already ships layouts via pref `helium.browser.layout` (HeliumLayoutType: 0 Classic, 1 Compact, 2 Vertical, 3 Dynamic) plus `helium.browser.vertical_right_aligned` and a Zen mode (`kHeliumZenMode*`), and Settings > Appearance already has a layout control. So no new tab strip was written. `patches/0007-tab-layout-chooser.patch` adds onboarding page "TabLayout" after PrivacyMode: two cards (Vertical tabs [preselected, Zen-like] / Horizontal tabs, with CSS mini-previews); Next calls new `setTabLayout` handler -> sets `helium.browser.layout` to Classic(0) or Vertical(2). Persisted by being a normal pref; the existing layout controller observes it, so it should apply immediately. First compile failed (`prefs::` resolves to a different namespace in onboarding_handler.cc -> `::prefs::kHeliumLayout`). Build 3m02s OK, bundle contains the page. Privacy-mode regression test still passes.
- Not done: Compact/Dynamic/right-aligned/Zen-mode choices are not offered in onboarding (only in Settings); no standalone way to reopen the layout chooser (use Settings > Appearance).

## Update (2026-10-20, ad blocking test) — VERIFIED headless
- `scripts/test_adblock.sh` (+ `scripts/adblock_test/{server,run}.py`, stdlib only, chromedriver from our build): ad/tracker hostnames are mapped to a local server via `--host-resolver-rules` (nothing leaves the machine); the page requests scripts from 10 ad/tracker hosts + 1 control host. RESULT: after 25 s warm-up on a new profile, all 10 blocked, none reached the server log, control loaded (PASS). A relaunched (warm) profile blocks all 10 immediately (PASS).
- Finding: on a BRAND-NEW profile with no warm-up, 8 of 10 ad hosts LOADED (uBlock not ready yet); `www.google-analytics.com` and `connect.facebook.net` were blocked even then by something other than uBO's startup (unidentified: not investigated). So the first seconds of a first-ever launch are unprotected. Not yet measured how long uBO needs; could matter for the privacy claim.
- `--disable-extensions` does NOT disable Helium's uBO (component extension), so no uBO-off baseline exists; the t=0 vs warm-up comparison is the evidence.
- NOT verified: cosmetic filtering, YouTube/video ads, blocked-request counter/badge, per-site allowlist, filter-list updates (`services.ublock_assets`: which lists ship bundled vs downloaded is unchecked), malicious-domain lists, uBO behavior in each privacy mode and in private windows.
- Next task: measure uBO startup delay on a new profile and find out which lists are bundled; then DRM/Widevine check.
- uBO startup + lists (2026-10-20): on a fresh profile, blocking is active within ~3 s of session start (0 s: 2/10, 3 s: 10/10 blocked). Of uBO's 19 default-on filter lists (third_party/ublock/assets/assets.json), 11 are BUNDLED locally (helium-annoyances/unbreak, ublock-filters/badware/privacy/unbreak/quick-fixes, easylist, easyprivacy, urlhaus-1 [malicious URLs], plowe-0) and 8 are REMOTE-ONLY (adguard-generic, adguard-spyware-url, adguard-cookies, fanboy-cookiemonster, ublock-cookies-easylist, easylist-newsletters, easylist-notifications, ublock-annoyances) so they only exist if list downloads (services.ublock_assets) work. Malicious-site protection therefore rests on the bundled urlhaus-1 + ublock-badware lists (not tested against a real malicious host, and bundled snapshot ages until updated).

## Update (2026-10-20, DRM/media first check)
- `scripts/drm_check.py <profile>` (chromedriver, stdlib): on a fresh profile in this build `MediaSource.isTypeSupported` = TRUE for H.264 (avc1), AAC, VP9, AV1 (proprietary_codecs/ffmpeg_branding=Chrome work), but `requestMediaKeySystemAccess('com.widevine.alpha')` = `NotSupportedError` -> NO Widevine CDM installed. Profile has an empty `WidevineCdm/` dir.
- How Helium supplies Widevine (source: patches/helium/core/component-updates.patch): the stock Chromium component updater, allow-listed to CRLSet + Widevine (`oimompecagnajdejgnnjijobebaeigek`), contacting `update.googleapis.com` through Helium's `trk:` wrapper, and ONLY if Helium services are on: `ShouldAccessComponentUpdateService` = services enabled + accepted schema + `kHeliumUpdateFetchingEnabled`. So DRM depends on the user accepting the "Helium services" onboarding step with browser updates enabled; otherwise no Widevine. This means contacting Google's update server and Widevine binary is fetched from Google (not bundled by us).
- NOT verified: that the CDM actually downloads and loads here, hardware decode/VAAPI, any service (Netflix, YouTube, Spotify). LEGAL: redistribution/auto-fetch terms for Widevine in a non-Google browser are unresolved (we do not bundle it; the fetch is Google's own component update) — needs a proper read of Widevine terms before we claim DRM support.
- Next task: user finishes onboarding on a new profile with services/updates on, waits, checks chrome://components, then run drm_check.py on that profile (browser closed); then play a DRM test.

## Update (2026-10-20, look & feel start)
- Helium already has Zen-like features: layouts (`helium.browser.layout`), `helium.browser.zen_mode` (+ `zen_mode_sidebar_pinned`, `zen_mode_top_chrome_pinned`: auto-hiding sidebar/toolbar = Zen "compact mode"), `helium.browser.vertical_right_aligned`, `helium.browser.centered_location_bar`. No custom theme/colors/branding of ours yet.
- `patches/0008-compact-mode-option.patch`: the tab layout onboarding step now also has a "Compact mode" toggle (default off) that sets `helium.browser.zen_mode`; `setTabLayout(layout, compact)` handler now takes 3 args. Built OK (2m58s), privacy regression test passes. GUI not yet seen by user.
- BUILD FIX: 2nd+ onboarding builds failed with grit `IdRangeOverflow` (51 IDs used > 48 allotted in tools/gritsettings/resource_ids.spec for components/helium_onboarding/resources.grd) because vite never cleans `gen/components/helium_onboarding/dist/assets` and old hashed files piled up. `scripts/compile.sh` now deletes that dist dir every run (vite reruns each build, ~1 min extra). If the page ever needs >48 files legitimately, resource_ids.spec must be patched.
- Next task: get a screenshot/description from the user of the current window (I cannot see the browser UI; I will not screenshot their desktop without permission), then decide concrete styling changes (accent color default theme, centered address bar, branding/name/icon).

## Update (2026-10-20, theme + wallpaper accent) — BUILT, headless-tested
- User screenshot finding: new profiles get Chromium's GRAYSCALE theme (`ThemeService::Init` sets kGrayscaleThemeEnabled for new profiles), which is why the UI looks dull.
- `patches/0009-theme-accent.patch` (+ `chrome/browser/helium_theme/`): (1) first start of a profile (pref `helium.theme.initialized`) with no theme: grayscale off + user color #20222E (dark slate, not pure black), variant TonalSpot; (2) opt-in `helium.theme.match_wallpaper` (or `--match-wallpaper[=path]`, which also sets the pref): reads the wallpaper file on a thread-pool task (<=64 MB), decodes it in the sandboxed data decoder (`DecodeImageIsolated`, shrink to 4 MB), `DominantColor` = saturation/lightness-weighted average (nullopt for gray/near-black/white images), applies it as the user color. Wallpaper lookup exists ONLY for Linux/Omarchy (`$XDG_STATE_HOME or ~/.local/state` + `omarchy/current/background`); other OS/desktops: option does nothing (planned: Windows, macOS, GNOME/KDE; Android = Material You). Nothing is uploaded.
- Gotcha: `ThemeService::SetIsGrayscale()` clears the other theme prefs (user color); call it BEFORE `SetUserColorAndBrowserColorVariant`. `UsingDefaultTheme()` is false while the grayscale supplier is active.
- `scripts/test_theme.sh` PASSES: new profile -> #20222e; vivid crimson test image -> #c8285a; gray image keeps fallback. Wallpaper-specific result for this machine reported by the script's last line.
- Chromium's own `kUsePortalAccentColor` (system accent via desktop portal) is enabled in this build; not tested (Hyprland/Omarchy likely provides none). The chain asked for: fixed fallback -> system accent -> wallpaper; only fallback + wallpaper are implemented/tested.
- NOT done: onboarding/settings toggle for "Match my wallpaper" (only flag/pref today), visual check by user, sidebar rework (URL bar in sidebar, bottom buttons, lower tabs).

## Update (2026-10-20, sidebar rework step 1: footer buttons) — BUILT, not seen in GUI
- `patches/0010-sidebar-footer.patch`: new `VerticalTabStripFooter` (chrome/browser/ui/views/tabs/vertical/) = row of 5 icon buttons (Settings IDC_OPTIONS, Extensions IDC_MANAGE_EXTENSIONS, Downloads IDC_SHOW_DOWNLOADS, History IDC_SHOW_HISTORY, Bookmarks IDC_SHOW_BOOKMARK_MANAGER via `chrome::ExecuteCommand`), horizontal when the strip is expanded, vertical when collapsed. Added to `VerticalTabStripRegionView` after the New Tab button container with a flex spacer so it sits at the very bottom of the sidebar. English-only tooltips (not in l10n). Built first try, 3m25s. Untested: look, icon choice (extensions uses kChromeExtensionIcon), collapsed layout, behavior of each button.
- Region view structure learned: vertical FlexLayout = [tab strip view][New Tab bottom container][spacer][footer][gemini placeholder]; top bar (back/forward/reload, address bar, extensions, profile, menu) is a separate full-width toolbar, `vertical_tab_strip_top_container` holds the collapse/expand control.
- Next steps of the rework (not started): (2) move the address bar/toolbar into the top of the sidebar (Zen style) — large layout change in browser_view_tabbed_layout_impl.cc; (3) lower the tab list a bit (margin).

## Update (2026-10-20, sidebar rework steps 2-3) — BUILT, GUI untested
- Tab list margin: `kTabListTopGap = 8` above the first tab (in `patches/0010-sidebar-footer.patch`, region view). 
- `patches/0011-sidebar-toolbar-experiment.patch`: EXPERIMENTAL switch `--sidebar-toolbar` (no pref/UI yet). In the vertical layout (non-floating/zen) the layout engine (`browser_view_tabbed_layout_impl.cc`, `CalculateProposedLayout`) now narrows the top container (toolbar, bookmark bar, separator) to the sidebar column width (`vertical_tab_strip_bounds.width()`, keeps the tab-strip side) and does not push the page down (`params.SetTop` skipped), so the page uses full window height and the toolbar sits above the tab list in the sidebar. Engine facts: VTS is laid out first (top offset = toolbar height), then the top container using `top_container_parent_params` (full width), then content `params`.
- Known/likely problems (unverified): ToolbarView at ~200-260 px width (it has a responsive/overflow layout, unverified); window caption buttons (min/max/close) are drawn by the frame at top-right and will overlay the page corner since the toolbar no longer reserves space for them; no window-drag region above the page; bookmark bar squeezed into sidebar width; infobar/find bar/side panel positions untested.
- Try: `scripts/run.sh newname --sidebar-toolbar` with vertical tabs chosen in setup (or an existing vertical profile).
- (2026-10-20, later) User tested: footer + tab gap OK ("rest seems fine"); URL bar still on top (unclear if `--sidebar-toolbar` was passed). Sidebar toolbar is now DEFAULT ON for the vertical layout; `--no-sidebar-toolbar` disables it (patch 0011 renamed behavior; file name unchanged). Rebuilt 3m19s. Not yet seen working by user.
- Wallpaper accent: user's wallpaper (`14.jpg`) is grayscale (avg #626262, zero saturation) so `DominantColor` correctly returns nothing and the dark fallback stays. Matching is opt-in (`--match-wallpaper` / pref `helium.theme.match_wallpaper`), no UI toggle yet, so it was not active in the user's run. Decision pending: make it default-on and/or add a toggle; for gray images consider a neutral tone derived from the image's brightness.
- WALLPAPER ACCENT NOW DEFAULT ON (2026-10-20, user decision): `helium.theme.match_wallpaper` default true (patch 0009 regenerated); applied at every start, but only over the default theme, the fallback color, or the color we applied last (`helium.theme.last_applied_color`); a user-chosen theme is never overridden. Dark fallback #20222E unchanged. `scripts/test_theme.sh` PASSES: fallback, vivid via switch, gray keeps fallback, default-on from a fake Omarchy link with no switch (#c8285a), user color preserved across restart. User's real wallpaper is gray -> stays #20222E. Still no UI toggle; Linux/Omarchy only. Rebuilt 3m32s.

## Update (2026-10-20, sidebar address bar restyle) — BUILT, GUI untested
- User screenshot after 0011: toolbar now at the top of the sidebar (works), but the address bar was cut off at the sidebar edge (single-row flex layout with the omnibox's minimum width), forward button/extensions/menu overflowed, square-ish look.
- `patches/0012-sidebar-toolbar-layout-and-address-bar.patch` (toolbar_view.{h,cc}, location_bar_view.{h,cc}): (1) `ToolbarView::IsSidebarToolbar()` (vertical layout, not zen, no `--no-sidebar-toolbar`) => TWO-ROW toolbar: the location bar is marked `kViewIgnoredByLayoutKey`, the flex layout handles row 1 (back/forward/reload/extensions/avatar/menu with the existing overflow behavior), `interior_margin` bottom reserves row 2, and `ToolbarView::Layout` places the address bar full width in row 2 (side margin = default margin + 4, gap 6). Single-row height caps skipped in this mode. (2) `LocationBarView::SetSidebarStyle()`: pill shape (radius = min(w,h)/2) via `CreateRoundedRectBackground` (when no border stroke), `GetBorderRadius()` half-height. (3) Copy-link button: trailing decoration (ImageButton, `kContentCopyIcon`, tooltip "Copy link") visible only while hovering the bar in sidebar style and not focused/typing (`UpdateCopyLinkButton`, driven by OnMouseMoved/Exited/OnOmniboxHovered); click runs `IDC_COPY_URL`, icon switches to `kCheckIcon` + tooltip "Link copied" for 1.5 s. English-only strings. Two compile errors fixed (kCheckIcon namespace, SetImageFromVectorIconWithColor signature). Build 5m12s (51 steps).
- Risks/unverified: whether hover reaches `LocationBarView` when the pointer is over the child omnibox (existing code uses OnMouseMoved + omnibox callbacks, I used the same hooks and `IsMouseHovered()`); focus ring radius still the old 8 px (installed once at init); pill background computed at paint from current size; row-1 overflow behavior at ~200 px; toolbar height with two rows; extension icons visibility. Privacy-mode regression test still passes.

## Update (2026-10-20, address bar on top + hover window controls) — BUILT, GUI untested
- User feedback on 0012: "slightly better"; wants the address bar ABOVE the button row, and the lone window close "X" (floating over the page, closes the browser on click) replaced by controls that slide down when hovering the top-right corner.
- `patches/0013-address-bar-first-and-hover-window-controls.patch`: (1) toolbar rows swapped: address bar in the top row (`interior_margin.top` reserves it, `Layout()` places it at the top margin), nav/extensions/menu row below. (2) `OpaqueBrowserFrameView`: when the sidebar toolbar is active (vertical layout, not zen, no `--no-sidebar-toolbar`) the minimize/maximize/restore/close buttons get layers and are hidden (opacity 0, translated up, `SetCanProcessEventsWithinSubtree(false)`, so existing `HitTestCaptionButton` ignores them); a `views::EventMonitor` on the window watches mouse moves (`root_location_f`), a hot zone (top 14 px, right 200 px) starts a 160 ms `SlideAnimation` that fades/slides them in; they hide 350 ms after the pointer leaves the buttons' bounds (+12 px). Built first try, 3m35s. Privacy regression test passes.
- Caveats: on Hyprland (tiling) the compositor may not expose minimize/maximize, so only the close button may appear; hover relies on mouse events reaching the window monitor (should include events over web content); with controls hidden the only mouse way to close the window is the hot zone (Ctrl+W/Ctrl+Q still work); other frame views (Windows/macOS/native Linux frame) untouched.

## Update (2026-10-20, nav row to the sidebar bottom) — BUILT, GUI untested
- User screenshot after 0013: address bar pill on top, then the button row (sidebar toggle, back, reload, profile, overflow, menu), tabs; wallpaper-derived TEAL theme visible (wallpaper accent works on the user's current wallpaper). User wants the button row at the BOTTOM-LEFT, under the tab list.
- `patches/0014-nav-row-to-sidebar-bottom.patch` (5 files): (1) `VerticalTabStripRegionView::SetSidebarLocationBar/TakeSidebarLocationBar` host the LocationBarView as first child (above the tab list; hidden in the collapsed rail); `BrowserView::vertical_tab_strip_region_view()` accessor. (2) `ToolbarView::LayoutCommon` (sidebar mode) REPARENTS the location bar into that region (`RemoveChildViewT` -> `SetSidebarLocationBar`), and moves it back (`AddChildViewAt(location_bar_child_index_)`) when sidebar mode ends; the old second-row hacks (interior margin top, manual bounds in `Layout`) were removed. (3) layout engine: in sidebar mode the VTS gets top_offset 0 and height minus the toolbar height; the top container is shrunk to the toolbar (bookmarks bar + separator hidden in this mode) and placed at the bottom of the sidebar column. Result expected: [address bar][tabs][New Tab]...[footer icons?]...[nav row]. Footer icon row (0010) is inside the VTS region so it sits just above the nav row.
- Compile errors fixed along the way: missing include of vertical_tab_strip_region_view.h in toolbar_view.cc; mixed-type initializer_list (BookmarkBarView*/View*). Last builds 5-6 min (touched browser_view.h -> many files). Privacy regression test passes.
- Risks (unverified): reparenting the location bar (focus order/F6, Ctrl+L, omnibox popup anchoring, accessibility); bookmarks bar is hidden in sidebar mode; layout min sizes; VTS corner/animation with top_offset 0; what happens when switching layouts at runtime.

## Update (2026-10-20, nav row hidden) — BUILT, GUI untested
- User: the nav row at the sidebar bottom "looks ugly" -> hide only what we just changed. `patches/0015-hide-nav-row.patch`: in sidebar mode the toolbar (sidebar toggle, back, reload, profile, overflow, menu, extension icons) is parked at y = client bottom (outside the window, clipped), VTS gets full height again; the address bar stays at the top of the sidebar (reparent logic from 0014 kept, which needs the toolbar to still lay out). Build 3m20s.
- CONSEQUENCES: no on-screen back/forward/reload/profile/app menu/extension (uBO popup) buttons in sidebar mode; use keyboard (Alt+Left/Right, F5/Ctrl+R, Alt+F or F10 menu if enabled), the footer icons (settings, extensions page, downloads, history, bookmarks), and `--no-sidebar-toolbar` to get the full toolbar back. Hidden buttons are still focusable by Tab (offscreen). Needs a decision: a compact way to reach back/reload/menu/uBO (e.g. extra footer buttons or hover-reveal).
- (2026-10-20) `patches/0016-sidebar-top-inset.patch`: address bar bumped the window edge because its 8 px top margin is collapsed away by the region's FlexLayout (`SetCollapseMargins(true)`); fixed with `flex_layout_->SetInteriorMargin(TLBR(10,0,0,0))` while the address bar is hosted (`kSidebarTopInset = 10`), reset when it is taken back. Built 3m33s, GUI untested.

## Update 2026-10-20 (redesign, folders, workspaces) - BUILT, only seen in a screenshot, NOT hand-tested
- 0017 footer button size (28 px); 0018 back/forward/reload INSIDE the address bar (user-verified OK); 0019 page card floats (8 px gap top/right/bottom, radius 8->12, also toolbar/main-region radius); 0020 taller vertical tabs (36 px, radius 12, side padding 8), "New folder" footer button (= Chromium tab group, IDC_CREATE_NEW_TAB_GROUP), workspaces.
- Workspaces (`chrome/browser/helium_workspaces/`, `.../tabs/vertical/workspace_switcher.*`): named tab sets in prefs `helium.workspaces` / `helium.workspaces_active` (per profile, shared by windows). Switch = save live tab URLs/pinned/groups, open target's tabs, close old ones. Limits: inactive tabs lose scroll/form state; all target tabs load at once; state saved only on switch (a crash keeps the live tabs via session restore); no rename yet; delete via right-click on a chip.
- Build: `scripts/compile.sh` OK (3m58s). Dry-run of each patch on its base snapshot (`build/snap/base*`) OK. Series replay on a pristine tree still never done.
- Screenshot showed: floating card, taller tab pill, chip "M" + "+", 6 footer icons. NOT verified: switching, creating/deleting workspaces, folder button, gap colour (looked white/black at the edges in one frame), collapsed-sidebar look.

## Update 2026-10-20 (dots + accent tint, patch 0021) - BUILT, not hand-tested
- Workspace chips replaced by dots (selected = longer pill, theme tokens) + "+" icon; Ctrl+Alt+Left/Right cycles workspaces (view accelerator in WorkspaceSwitcher; may not fire if the page or the desktop grabs the keys).
- Looks: dark frame (sidebar + gap) = SysHeader blended 16% with SysPrimary; selected tab pill blended 22% with SysPrimary (material mixers). All from theme tokens, so it follows the wallpaper accent. Finding: profile `mytest` has the FALLBACK accent 0x20222E (not a wallpaper colour): the current Omarchy wallpaper (`~/.local/state/omarchy/current/background`) gave no usable accent, or was not applied; check the log line "Wallpaper has no usable accent" before judging the tint.

## Update 2026-10-20 (design shape + glass pass 1, patch 0022) - BUILT, not hand-tested
- `/impeccable shape` done: `PRODUCT.md` written; user chose direction "Wallpaper-Lit Glass" (sketch `.impeccable/mocks/decision/model-pick.html`, other cards in the same folder; generator `build/tools/gen_sketches.py`). Brief confirmed by the user.
- 0022: sidebar lit by a top-to-bottom accent gradient (`VerticalTabStripRegionView::OnPaintBackground`), page-card outline tinted with the accent. FINDING: Hyprland `decoration:blur:enabled` is false on this machine, so real see-through blur is NOT used (a translucent window would be see-through without blur and unreadable). The glass look is faked with tinted gradients; real blur could be an optional later setting (user must enable Hyprland blur themselves; do not edit their Hyprland config).
- Next passes: tab group labels (small caps), hover/selected pill refinement, motion (pill slide, dot stretch), contrast guard for light wallpapers, then new tab page in the same language.

## Update 2026-10-20 (small caps folders + tab pill slide, patch 0023) - BUILT, not hand-tested
- Tab group (folder) labels: upper-cased, 2 pt smaller, semibold (`TabGroupHeaderLabel`; also affects the horizontal strip). Group header keeps its coloured chip.
- Tab selection animation (`TabView::IsSelectAnimationRunning`, `vertical_tab_style_views.cc`): 200 ms wipe. The new tab's pill grows from the edge facing the previous tab, the old tab's pill retreats toward the new one, so it reads as a sliding pill. It is NOT a single shared pill: each tab paints inside its own bounds, so a jump over several tabs shows two wipes, not one long slide. A true shared pill view would need changes in the collection/z-order layout code (risky).
- Risks to check by hand: new-tab creation, closing the active tab, drag, tabs in folders, collapsed sidebar, many quick switches.

## Update 2026-10-20 (liquid glass + wallpaper sync, patch 0024) - BUILT; prefs verified headless, look NOT seen
- ROOT CAUSE of "not syncing": the current wallpaper (`~/.local/state/omarchy/current/theme/backgrounds/14.jpg`, Omarchy theme `snow_black`, colors.toml accent #888888) is pure grayscale (saturation 0), so no accent exists and the old code kept the bluish fallback 0x20222E. Now a grayscale wallpaper applies a neutral (grayscale) theme. VERIFIED headless: profile `mytest` Preferences -> `browser.theme.is_grayscale2: true`, `helium.theme.last_applied_color: 0`.
- Wallpaper change is now watched (`helium_theme.cc` FilePathWatcher on `.../omarchy/current`, 600 ms debounce, last profile only): switching the Omarchy theme/wallpaper should recolor the running browser. NOT tested.
- Glass: sidebar paints the blurred wallpaper (48 px box-filtered copy, 55% alpha) under the accent gradient, a white sheen from the top and a 1 px light right-edge rim; selected tab pill gets a faint light rim. No real compositor blur (Hyprland blur is off).
- Idea if a colourless theme feels flat: read the Omarchy `colors.toml` accent as a second source, but snow_black's own accent is neutral gray too.

## Update 2026-10-20 (desktop colour sync, patch 0024) - BUILT; Linux verified headless; Windows/macOS written, NEVER compiled
- Patch 0024 earlier attempt (grey theme + blurred wallpaper in sidebar) was REVERTED at the user's request; patch 0022's sidebar accent gradient and 0023 stay.
- New 0024 `desktop-color-sync`: accent source order = the desktop's own accent, else the wallpaper's dominant colour, else the fallback. Linux/Omarchy: `~/.local/state/omarchy/current/theme/colors.toml` `accent`. Windows: `HKCU\Software\Microsoft\Windows\DWM\AccentColor` + `SPI_GETDESKWALLPAPER`. macOS: `[NSColor controlAccentColor]` + `desktopImageURLForScreen:` (`helium_theme_mac.{h,mm}`, added to `is_mac` sources). Re-applies live: NativeTheme observer (all platforms) + file watcher on Omarchy's `current` dir (Linux), 600 ms debounce.
- VERIFIED (Linux, headless): profile `mytest` got `user_color2 = 0x888888` = the `snow_black` theme's accent. That theme is monochrome, so the browser is grey-neutral; a colourful Omarchy theme should give colour (NOT yet tried), live switching NOT tried.
- NOT verified: any Windows or macOS behaviour (code written blind, not compiled); GTK/GNOME/KDE Linux desktops have no source yet (fall back to wallpaper only if the Omarchy path exists, else the fallback colour).

## Update 2026-10-20 (frame follows desktop background, patch 0025) - BUILT, look not seen
- User feedback on 0024: "doesn't look bad but isn't using my wallpaper's color scheme". Diagnosis: current Omarchy theme `snow_black` is monochrome (bg #000000, accent #888888, grayscale wallpaper), and only the accent seed was synced, so the frame was a generic Material tone, not the theme's black.
- 0025: the desktop theme's `background` (Omarchy colors.toml; Linux only so far) is read with the accent; the dark/light frame (sidebar + page gap + toolbar) is that colour blended 9% with the accent (mixer `material_chrome_color_mixer.cc`, only when its brightness matches the colour mode; else old behaviour). A change repaints via NativeTheme notify (no loop: only fires when the value changes).
- Still NOT synced: foreground/text colours and the full 16-colour palette (could drive folder chips, workspace dots, tab group colours), Windows/macOS have no desktop-background source (frame stays accent-derived there).

## Update 2026-10-20 (two-colour wallpaper fade, patch 0026) - BUILT, look NOT seen
- User: "take 2 colors from my wallpaper and fade them into each other in the browser; currently it doesn't work at all".
- 0026: `ExtractGradientColors` picks the strongest hue bin from the decoded wallpaper plus the strongest hue >=60 deg away (one hue family -> that hue + 40 deg neighbour; grayscale wallpaper -> its 5th and 95th percentile grays). `ThemedBackground::PaintBackground` (frame, toolbar and sidebar-area backgrounds) now fills a diagonal gradient across the whole window between them, lightness squeezed to 0.07-0.32 in dark mode (0.70-0.98 light) so text stays readable. Accent now comes from the wallpaper first, the desktop accent only as fallback. Re-applies on wallpaper/theme change (watcher from 0024).
- Caveats: the current wallpaper (`14.jpg`) is pure grayscale, so the fade is two dark grays, subtle by design. Views that do not go through `ThemedBackground` (native window frame strip, popups, web content, new tab page) are not covered. Not seen in a window.

## Update 2026-10-20 (no more blue, patch 0027) - BUILT; prefs verified headless, look not seen
- User: the fade was "black with blue"; no blue in their theme. Cause: Material's tonal-spot palette gives a neutral gray seed (#888888) a BLUE hue (HCT hue ~209) and chroma, tinting everything that uses SysPrimary/SysHeader; the old fallback 0x20222E was bluish too.
- 0027: a desktop accent with HSL saturation < 0.15 now applies the grayscale theme instead of tonal-spot; the coloured fallback is gone (new profiles start grayscale). VERIFIED headless: profile `mytest` -> `is_grayscale2: true`, `last_applied_color: 0`. Other profiles flip on their next launch.
- Look not seen; if blue remains, the remaining suspects are views that use fixed Chromium colours.
- Snapshot saved: `designs/glass-v1/` (patches 0001-0027 + restore notes), 2026-10-20.

## Update 2026-10-20 (wallpaper sync verified end to end, patch 0028)
- User approved the Zen-like mock `designs/zen-like/mock.html` (vertical/horizontal layout switch, wallpaper two-colour fade, essentials tiles, compact sidebar) and begged for correct wallpaper sync.
- Findings: Omarchy's own background plugin reads `$XDG_STATE_HOME/omarchy/current/background` (checked in `/usr/share/omarchy/shell/plugins/background/Background.qml`), the same file the browser reads. 13 of the 15 backgrounds of the `snow_black` theme are pure grayscale; only `7.png` (and weakly `1.jpg`) have colour, so a grey wallpaper correctly gives a black-to-grey fade.
- 0028: the two-colour pair is saved in prefs (`helium.theme.gradient_a/_b`) so the frame is right on the first paint of the next start; a hue now counts only if its mean saturation >= 0.2 (noisy near-grays used to produce a bluish second colour, e.g. 1.jpg); dark-mode lightness band 0.06-0.38.
- VERIFIED headless, via `--match-wallpaper=<img>` and reading prefs, all 15 theme wallpapers: gray ones -> black..gray pair + grayscale theme; `1.jpg` -> 884d51 / 88704d (rose, ochre); `7.png` -> f3e9dd / eef3dd (pale cream, pale green) + accent e2d9ce. NOT verified: how it looks on screen, live switching of wallpapers while open.
- Next (approved mock): essentials tiles, horizontal-layout restyle, compact (hover-reveal) sidebar, folders/workspace headers as in the mock.

## Update 2026-10-20 (essentials tiles, patch 0029) - BUILT, look NOT seen
- Pinned tabs in the vertical strip are now "essentials" tiles: max 4 per row, square (height = width), faint white 8% fill when not selected (`pinned_tab_container_view.cc`, `vertical_tab_style_views.cc`). Chromium already laid pinned tabs out as a grid; this caps and squares it.
- Compact (hover-reveal) sidebar = Helium's existing zen mode, chosen at onboarding ("compact mode", patch 0008); not rebuilt. Horizontal tabs = existing layout choice (patch 0007); it gets the same wallpaper fade via `ThemedBackground`, but its tab/toolbar styling was NOT restyled and not checked.
- Still to do from the mock: horizontal-layout restyle check, workspace name label above the tab list, a Settings toggle for vertical/horizontal that is easy to find (today it is the first-run step and chrome://settings).

## Update 2026-10-20 (back to one wallpaper colour, patch 0030) - BUILT; extraction verified headless, look not seen
- User: "focus on aesthetics; just sync ONE color from my wallpaper and make it the browser theme like long ago".
- 0030 removes the experiments: wallpaper two-colour fade painter (`themed_background.cc` back to a plain fill), persisted gradient prefs, desktop-background frame recolour, sidebar accent gradient + card-outline tint (0022), frame/tab-pill accent blends (0021 mixer part). Kept: workspaces dots, small-caps folders, tab selection wipe, essentials tiles, multi-platform accent sources (0024), grayscale theme for neutral colours (0027).
- `DominantColor` now picks the single strongest hue (12 bins), only if mean saturation >= 0.2 and it covers enough of the image; the result is the theme seed (tonal spot). Otherwise the desktop accent (Omarchy colors.toml) -> neutral grayscale theme.
- VERIFIED headless on the theme's wallpapers: `1.jpg` -> 884d51 (dusty rose theme), `7.png` -> f3e9dd (pale cream), `8/14/4` -> grayscale. The user's current wallpaper `14.jpg` is gray, so they get the grayscale theme; they need a coloured wallpaper to see colour.
- 0031 faster wallpaper sync: decode cap 4 MB -> 512 KB, watcher debounce 600 -> 150 ms; extraction re-verified (1.jpg 884d51, 7.png f3e9dd, 8.jpg gray).
- 0031: watcher debounce 150 ms (a 512 KB decode cap was tried and reverted to 4 MB; the gray results seen in that test were only because the user had switched Omarchy theme to city-783 and my test paths vanished). Verified on the new theme: 7 of 10 wallpapers give reds; 3 are .mp4 video wallpapers (cannot be decoded; they fall back to the theme accent in colors.toml).

## Update 2026-10-20 (black box at the edge, patch 0032) - BUILT, not seen
- User screenshot showed a dark box at the top-right edge. Pixel check of their screenshot: the 8 px gap right of and below the page card was fully TRANSPARENT (alpha 0, desktop shows through) except the top ~34 px strip which was painted with the frame colour, so that strip looked like a black box. Cause: nothing painted behind the floating card (patch 0019). Fix: `BrowserView` gets a solid `kColorToolbar` background so the whole gap is the frame colour.
