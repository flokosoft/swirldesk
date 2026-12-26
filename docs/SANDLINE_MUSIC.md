## Current scope — 1.5.0-rc.2

The existing Music implementation is shared by all six built-in themes. Open via adjacent Waybar controls before workspaces, Control Center or SUPER+M. It uses the active theme palette and closes on theme change; reopen for the new palette. The historical details below describe their original implementation and subsequent fixes. See [RC2 audit](THEME_UTILITIES_RC2_AUDIT.md) for current scope and tests.

## 1.4.1-test.2 — Adjacent SANDLINE utility buttons (2026-12-10)

Based on the SHA256-verified 1.4.1-test.1 archive. At the maintainer's request, Music and Notes now sit next to each other after the workspaces on the left, with matching minimum content widths, padding and height, 4px combined inner margin and larger outer margins. CPU and the remaining system modules stay on the right; the flexible center and title limit are retained. `SUPER + M` opens Music and `SUPER + N` opens Notes only in SANDLINE. Existing `SUPER + SHIFT + M` (notifications) and shared keybinds remain unchanged. Tooltips and shortcut help reflect both bindings. No new dependencies, no changes to widget implementations, database, Firefox/SSC, monitors or other themes. Live Waybar hitboxes and private keybind conflicts still require verification. Remote HEAD not checked, no push. See WAYBAR_UTILITIES_AUDIT.md.

## 1.4.1-test.1 — SANDLINE Waybar utility usability (2026-12-10)

The maintainer reported all RC1 live checks passing, published 1.4.0, and later reported that the Notes button between Music and CPU could not be clicked. Exact SHA256-verified final publication archive used; remote HEAD has not been independently checked. Notes moves to the left after workspaces; Music remains right. Both use labelled, padded, bordered buttons with hover contrast, CPU gets a small left inset. Center title limited to 22 characters and `fixed-center: false` to favor flexible layout. `SUPER + N` opens Notes only with SANDLINE active; no packaged binding conflict found; local external bindings must be checked. `SUPER + SHIFT + N` remains display-name setup. Shortcut help and tooltip updated. No edits to shared keybinds, installer, database, player code, other theme files, Firefox/SSC, monitors or dependencies. Actual Waybar click allocation and Hyprland runtime not reproduced; live acceptance on dock/mobile monitors required. This is a maintenance preview, not a new public tag.

# SANDLINE MUSIC — 1.4.0-test.8

## Usage
Open SONE and start a track. Select SANDLINE, click the music note on the Waybar, or use Control Center → Audio → SANDLINE Music öffnen, or run `swirl-music`. No new package, service or autostart. GTK3/Gio (already required) and a session D-Bus are necessary. `playerctl -l` and `playerctl -p sone status` are optional local diagnostics if playerctl is installed; use the actual name printed by `playerctl -l`. The widget is a controller, not an audio player or TIDAL client. Closing it does not stop playback.

AUTO chooses a playing player before paused/stopped players, preferring a name containing `sone` when equally playing; manual selection overrides AUTO until the chosen service disappears. Lists MPRIS2 bus names; reads Player GetAll, normally once per second while open. Calls address the current unique D-Bus owner, not a replaceable service name. No shell evaluation of metadata. The widget shows title/artist/album, status, cover, time, seek, playback, previous/next, shuffle, repeat and per-player volume where reported and supported. Missing/invalid values yield N/A or disabled controls; writable properties may still be rejected by player. It does not change PipeWire, ALSA, system volume, TIDAL/SONE settings, playback pipeline or authentication. Volume is a user-triggered MPRIS request only; it may be unsuitable or ignored in exclusive/bit-perfect mode. No fake spectrum display.

Local `file://` art is read as bounded regular-file data (PNG/JPEG/WebP). Remote art is disabled by default; optional checkbox per window permits direct HTTPS fetches only for `/images/` on `resources.tidal.com` and `images.tidal.com`, no credentials/query strings/redirects, 4 MiB limit, 4-second socket timeout, image scaled to fit. This does not inherit SONE-specific proxy settings, so leave disabled if SONE uses its own proxy or if no external requests are wanted. Other remote providers or unavailable local paths fall back to a generic icon. No cover files or playback history are saved; no network access is required for MPRIS. Closing a window terminates the application; outstanding background requests are not persisted.

SANDLINE-only floating centered window, no workspace pinning. GTK Application ID prevents duplicate windows in a normal session bus. Escape, close, theme exit supported; player keeps playing. The Waybar icon is a static launcher, no polling when closed. Other four themes, Firefox/SSC, Greetd, monitor rules, artwork and audio keybinds unchanged.

## Live test
With SONE playing, verify discovery and title/artist/album, cover (if local or explicitly enabled TIDAL art), transport, seek, shuffle/repeat and volume only where supported, AUTO/manual choice with second player, close/reopen, Waybar/Control Center, theme exit and unchanged playback quality. Verify no player idle and disappearance states. If missing, inspect `playerctl -l` and SONE MPRIS settings; do not enable MCP or change sandbox permissions for this widget. Actual SONE/GTK/D-Bus integration has not yet been executed in the build environment.

References: SONE upstream README https://github.com/lullabyX/sone/blob/master/README.md (MPRIS integration), MPRIS specification https://specifications.freedesktop.org/mpris/latest/Player_Interface.html.

## 1.5.0-test.5 — T-SERIES Music & Notes (2026-12-10)
