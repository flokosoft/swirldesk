# Firefox integration — 1.4.0-test.6-HF3

Five local UI-only palettes: FIELD coyote, MATRIX green, DEBIAN rose, GRAPHITE slate blue, SANDLINE sand. Explicit selected-tab contrast and accent line. SANDLINE uses warm graphite backgrounds. CSS scoped to browser.xhtml, not web content. No sandbox, preferences, policy, extensions, browser process or SSC wrapper changes. No userContent.css. Firefox internal selectors may change across releases.

## Enable or migrate the actual profile

Copy the absolute profile path from about:support. In about:config enable `toolkit.legacyUserProfileCustomizations.stylesheets` if allowed; do not bypass locked policy. Keep Firefox's own Appearance/Website appearance dark if desired. Close Firefox fully. Run `swirl-firefox status 'PROFILE'`. For an empty profile CSS or exact HF2 link run `swirl-firefox enable 'PROFILE'`. If you manually copied/edited the CSS and wish to replace it, run `swirl-firefox adopt 'PROFILE'` explicitly: a unique `userChrome.css.pre-swirldesk-*.bak` in the same chrome folder retains the original bytes. Do not adopt unrelated private customizations unless you actually want to replace them. Foreign links and symlinked chrome folders are refused. Only an owned direct path within HOME with prefs.js is accepted. No automatic profile discovery.

Restart via the normal SSC shortcut. On each theme selection or login, `swirl-firefox sync` updates registered unmodified local copies, with a SHA256 check and atomic file replacement; Firefox must be fully restarted to read the new CSS. `status` verifies the copy, not real browser rendering. Runtime registry lives in `~/.config/swirldesk/state/firefox-profiles.json`; missing/edited CSS is not recreated during automatic sync. If the registry is missing or a write was interrupted, the tool fails closed and regards unrecognized CSS as private. `sync` can be run manually after an upgrade. It never writes prefs.js, user.js or modifies SSC restrictions. Browser appearance can stay manually dark. Website colors are chosen by each website, not this integration.

## Disable / recover

Close Firefox and run `swirl-firefox disable 'PROFILE'`. Only known managed CSS or the exact legacy link is removed. If you adopted your own CSS, manually restore the backup printed by adopt (copy it to chrome/userChrome.css after disable, with Firefox closed). Existing backups remain untouched. Unrecognized CSS is never overwritten or deleted. Restore the previous about:config setting only if appropriate for other CSS. Restart normally. `sync` reports edited/missing registered files and leaves them untouched; use `adopt` only if you intend to replace an edited regular file again, with another backup.

## Validation

Test actual ESR startup in the SSC sandbox; switch all five themes and restart Firefox for each. Check tab text, active accent, context menus, URL field and security configuration. Test relogin. Native dialogs and website colors remain outside scope. GTK integration from HF2 unchanged. Previous HF2 symlink-only workflow superseded. No weakening sandbox to expose SwirlDesk paths.


## 1.5.0-test.1 — T-SERIES

1.5.0-test.1 adds a sixth palette T-SERIES through the existing registered-profile CSS synchronization. No additional profile registration needed, restart Firefox.

## 1.7.0 — FLIGHTDECK

FLIGHTDECK uses the same registered-profile sync. Fully quit and reopen Firefox. If the old accent remains, run `~/.config/swirldesk/bin/swirl-firefox sync`; private or edited CSS is refused, not adopted automatically. No SSC configuration or browser prefs are changed.
