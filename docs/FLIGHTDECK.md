# FLIGHTDECK

A seventh SwirlDesk theme inspired by civilian aviation: dark slate
`#161f2a`, cyan `#55dde5`, green `#91df79`, warning and critical states.

Select `swirldesk-flightdeck` with Super+Shift+T. Open the floating
Control Center with Super+Space or the Waybar label/wing. Its class and
title rules are monitor-local. The panel uses real existing system data
and actions, not flight-simulator telemetry. Display and Themes replace
the concept's unsupported Night Light/Dark Mode controls; DND remains
functional. Gtk user stylesheet collisions are handled inside the app.
Music and Notes share existing code and data. Firefox may need a full
quit/restart; profile sync is explicitly registered and hash-guarded.
The 1.7.1 patch adds the optional FLIGHTDECK greetd/tuigreet palette
(see [GREET](GREET.md)) and GTK3/GTK4 menu and popover state styling.
Restart Thunar when no file operations are running if a previous GTK
palette remains visible. Existing fixed login-theme preferences are
retained; AUTO follows the desktop after explicit greeter migration.

The Waybar wing SVG and Fastfetch character art derive from the same
geometry. Braille character appearance depends on terminal font fallback;
plain config drops Nerd Font labels. The wallpaper is original generated
art, scaled to the display; no manufacturer marks or endorsement.
Native Waybar 0.16 named tray overrides are used; full look on 0.12 is
not guaranteed. NM remains dynamic and the WG helper is unchanged.

## Regeneration (source staging only)

```bash
python3 tools/icon-builder/flightdeck_wing.py /tmp/flightdeck-wing-new
python3 tools/icon-builder/build-integrated.py /tmp/swirldesk-icons-new
python3 master/generate_flightdeck_cursors.py /tmp/flightdeck-cursors-new
```

All destinations must not exist. Source files are already integrated;
never regenerate over a running desktop. Install via the normal master
installer from a separate checkout after a conflict-free dry-run. Former
pilot rollback scripts are not intended for the consolidated release.
