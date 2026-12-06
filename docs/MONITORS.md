# Native monitor management (Hyprland only)

## Ownership

SwirlDesk uses native Hyprland rules. Do not start `xfsettingsd` in Hyprland or apply `nwg-displays`/`wlr-randr` output settings in a managed session: on 0.55.2 an external settings daemon overrode native positions and runtime commands. Disabling xfsettingsd and logging in again resolved the ThinkPad issue. Installed XFCE packages are not uninstalled, and KDE/Plasma is untouched. GTK settings continue to use existing theme settings.ini/CSS links; XSettings behavior requires live verification.

Fresh installations have an empty `~/.config/hypr/swirldesk-dock.conf` and automatic native fallback (`preferred,auto,1`). Without `~/.config/hypr/swirldesk-dock.json` the watcher exits without changing displays. Existing users with the v0.2 migration keep both local files unchanged. No monitor serial numbers or local workspace snapshots are shipped.

## Optional two-external-monitor dock

This version supports the tested topology: internal eDP and two known external displays, or internal alone. All outputs use scale 1, transform 0, nominal 60 Hz. Other topology combinations are left untouched. Geometry may be specified locally; not a universal layout editor. External rules must match the JSON geometry. The watcher moves only the internal output, verifies all three positions, and restores existing workspaces and theme wallpaper. No additional display manager.

Obtain exact descriptions using `hyprctl monitors all`. Use an editor to create the two files below, replacing placeholders with actual descriptions, connector and geometry. Example only; do not copy literal placeholders into a running configuration.

`~/.config/hypr/swirldesk-dock.json`:
```json
{
  "left": "LEFT DISPLAY DESCRIPTION",
  "right": "RIGHT DISPLAY DESCRIPTION",
  "internal": "eDP-1",
  "dock_layout": {
    "left": [1920, 1080, 0, 0],
    "right": [1920, 1080, 1920, 0],
    "laptop": [1920, 1200, 1920, 1080]
  }
}
```

`~/.config/hypr/swirldesk-dock.conf`:
```ini
monitor = desc:LEFT DISPLAY DESCRIPTION,1920x1080@60,0x0,1
monitor = desc:RIGHT DISPLAY DESCRIPTION,1920x1080@60,1920x0,1
monitor = eDP-1,1920x1200@60,1920x1080,1
```

The `internal` and `dock_layout` fields are optional; the example values are the backwards-compatible v0.2 defaults. Use supported resolutions, scale and nonoverlapping positions. The local profile is read at watcher startup, so log out and back in after changes. On mobile the internal screen moves to 0x0. External DP numbers may change. The manager leaves workspaces 1–8 freely movable, remembers their last dock allocation in memory, and sets 9 to left (Signal), 10 to laptop (Windows); in mobile mode 9/10 both target laptop. No forced creation of empty workspaces; active workspace/focus not restored. MATRIX uses its existing profile hook when the selected wallpaper matches; FIELD/Debian/Graphite use saved wallpaper restore. Custom wallpapers are preserved. Since 1.1.1, after a recognized topology transition the manager invokes the shared session-scoped Waybar helper once after visual restore. It also restarts after a transient topology change returning to the same connector signature if observed. Plain config reload does not restart Waybar. Unknown persistent topologies remain unmanaged. Visual restore failure does not suppress bar restart. The helper uses TERM, waits up to five seconds, does not force kill, and refuses to start another instance if the old one remains. Runtime log: `$XDG_RUNTIME_DIR/swirldesk-waybar-*.log`. Manual recovery: `python3 ~/.config/swirldesk/scripts/waybar-restart.py restart`. Since 1.1.2, expected transient runtime errors keep the watcher alive with a 2-second retry delay. IPC reconnect to the same instance is bounded to 30 seconds. UI operations retry independently up to three manager attempts; each Waybar helper invocation can attempt up to three starts, checking child survival for two seconds. Process survival does not prove a visible bar. Startup ensures one Waybar process. Rotating log: `~/.local/state/swirldesk/monitor-manager.log` (512 KiB plus two backups). Diagnose with `hyprctl monitors`, `hyprctl configerrors`, `pgrep -af '[m]onitor-manager.py watch'`.

For unmanaged arrangements use only native monitor rules in the local `.conf`; leave JSON absent. `swirl-monitors` now opens an informational dialog, not nwg-displays. `swirl-monitors status` prints monitor JSON. `swirl-monitors sync` is a manual recovery command; stop the watcher first to avoid concurrent changes, then log in again to restore normal monitoring. No GUI layout editor in this release.

## Lid and upgrades

Lid-close uses the confirmed suspend-only policy; no output is disabled. Mobile suspend only if a single eDP display is reported; existing lock-session and suspend path retained. No logind config changes. The old open/closed profiles and watcher are retired. The master installer migrates exact known versions of the four affected Hyprland files; unknown local edits or separate include files cause a preflight conflict. Other protected configuration stays protected. Known obsolete files are backed up and removed; modified obsolete files are retained inactive. Old home/state profile symlinks and nwg files are not used; leave them until backed up, then remove manually if desired. Never re-run historical overlay installers.
