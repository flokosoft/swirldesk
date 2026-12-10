# SwirlDesk 1.4.2 — SANDLINE

Debian 13 · Hyprland · five selectable themes: FIELD, MATRIX, DEBIAN, GRAPHITE, SANDLINE. **Release source prepared for maintainer review; public distribution clearance pending.** Plasma is retired. See [current handoff](docs/HANDOFF.md) and [RC1 audit](docs/RC1_AUDIT.md) before installation.

Maintenance release: Music and Notes are adjacent, equally styled Waybar buttons before the workspaces on the left. With SANDLINE active, `SUPER + N` opens Notes & Tasks and `SUPER + M` opens Music. The maintainer confirmed the new layout in 1.4.2-test.1. Final promotion changes version and documentation only.

SANDLINE combines warm graphite/coyote styling, original golden desert wallpaper and Kitty Fastfetch artwork (text fallback elsewhere), icon and XCursor sets, Starship prompt, native GTK Control Center, live system monitor, MPRIS music controller (SONE live-confirmed in TEST 8), and local SQLite Notes & Tasks. Firefox chrome integration is opt-in for each profile; five theme palettes, profile-local CSS, no SSC/security setting changes. Qt5/Qt6 palette setup is opt-in, not global. Optional greetd/Tuigreet supports all five palettes.

## Install or upgrade

From a separate clean checkout or extracted archive, as your normal desktop user (not sudo). After publication, obtain a tagged checkout over SSH (GitHub SSH access required):

```bash
git clone --branch v1.4.2 --single-branch git@github.com:flokosoft/swirldesk.git
cd swirldesk
```

For an existing installation:

```bash
./bin/swirldesk-doctor --source
./install.sh --upgrade --no-packages --dry-run
./install.sh --upgrade --no-packages
```

Only run the last command after a conflict-free dry run. Close Notes & Tasks before upgrading and keep a private backup. Fresh Debian 13: `./install.sh --fresh` (optional `--enable-backports`), or `--no-packages` only if dependencies already exist. Install Nerd Fonts separately; font files are not included. Ensure `~/.local/bin` is on PATH. Do not copy release files directly over the running installation or apply historical overlays. See [installation and recovery](docs/INSTALLATION.md).

## Daily use

- Super+Shift+T: choose a desktop theme. Reselect SANDLINE and reopen GTK applications after upgrades.
- Super+Space: Control Center. In SANDLINE, `swirl-system`, `swirl-music`, `swirl-notes` open the on-demand widgets; Waybar provides shortcuts.
- `swirlfetch`: original desert artwork in local Kitty; text fallback elsewhere.
- Super+Shift+E: ordered logout. Monitor profiles, Signal workspace 9, Windows VM workspace 10 and existing SSC wrapper binding remain local/unchanged.
- Notes data: `${XDG_DATA_HOME:-$HOME/.local/share}/swirldesk-notes/notes.sqlite3`; back up at rest. Database not included or additionally encrypted.

[Firefox setup](docs/FIREFOX.md) · [Qt and cursor](docs/SANDLINE_DESIGN.md) · [Optional greeter setup](docs/GREET.md) · [System monitor](docs/SANDLINE_SYSTEM.md) · [Music](docs/SANDLINE_MUSIC.md) · [Notes](docs/SANDLINE_NOTES.md) · [Monitor management](docs/MONITORS.md)

## Release validation

Version 1.4.2 promotes the accepted placement preview with no runtime changes. Its 42 targeted test passes and isolated upgrades are documented in the Waybar utilities audit. Version 1.4.1 promotes the accepted TEST 2 maintenance build without runtime changes. TEST 2 recorded 42 targeted test passes and successful upgrades from 1.4.0 and TEST 1. The maintainer subsequently reported that everything works; this is user-reported feedback, not a separate per-output regression. Version 1.4.0 was a version/documentation-only promotion of RC1. The maintainer reported all 21 live checks successful, including all five themes, Qt5/Qt6, SONE, Notes, Firefox/SSC, dock/mobile and login. RC1 recorded 172 successful automated test executions (including repeated inherited tests). Fresh APT installation on a pristine Debian 13 system and independent runtime performance measurements remain unverified. No automatic system configuration or login-manager restart. See [final publication audit](docs/PUBLICATION.md), [asset review](docs/ASSET_REVIEW.md) and [RC1 audit](docs/RC1_AUDIT.md). Public release requires maintainer clearance of code and asset rights and reconciliation with current GitHub HEAD. No remote push of 1.4.2 has been performed in this preparation.

[Release notes](docs/RELEASE_NOTES.md) · [Changelog](docs/CHANGELOG.md) · [Validation history](docs/VALIDATION.md) · [Project state](docs/PROJECT_STATE.md) · [Handoff](docs/HANDOFF.md) · [Decisions](docs/DECISIONS.md)
