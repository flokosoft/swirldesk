# SwirlDesk 1.3.1 — Installation, upgrade and recovery

Run the central installer as the desktop user, not sudo, from a separate clean checkout or extracted archive. Never copy release files directly over the running tree. Back up your installed tree and personal configurations separately and privately. The installer uses sudo only for optional package operations.

## Fresh Debian 13

```bash
./bin/swirldesk-doctor --source
./install.sh --fresh
```

Optional `--enable-backports` explicitly authorizes adding official Debian 13 backports. Use `--no-packages` only if all dependencies are present. Install JetBrainsMono Nerd Font separately and ensure ~/.local/bin is in PATH. Debian theme is the initial default. Select any of the four themes with Super+Shift+T. No automatic display manager, PAM or default shell changes. Real fresh APT install remains unverified. Plasma and the former `--plasma` option are retired. Do not apply historical overlays.

## Upgrade

```bash
./bin/swirldesk-doctor --source
./install.sh --upgrade --no-packages --dry-run
./install.sh --upgrade --no-packages
```

Run the third command only after a conflict-free dry run. KEEP indicates protected local files; KEEP ALIAS means a verified historical alias. Unknown managed changes require deliberate review and merge, never force a conflict away. Known retired Plasma files are backed up and removed; modified retired files are preserved. System KDE packages and user KDE configuration are not automatically purged. See HYPRLAND_ONLY.md. Preserve GTK and Hyprland portal packages. Monitor JSON/conf and valid personal wallpaper cache remain local. Reselect DEBIAN or GRAPHITE to adopt the new standard Nord wallpaper. Use SwirlDesk logout (Super+Shift+E or power menu) for the next login. Check ~/.local/state/swirldesk/startup.log and monitor-manager.log.

## Optional login theme

Existing supported FIELD greetd installations can be migrated separately using `~/.config/swirldesk/scripts/greet-theme-install.sh check` and, if supported, `install`. See GREET.md for scope and rollback. Do not rerun this system migration if already working. No PAM changes or automatic greetd restart.

## Personal backup and recovery

Back up ~/.config/swirldesk/state, custom files and local configurations, ~/.config/hypr, ~/.local/state/swirldesk, existing home config links, VM/libvirt storage and definitions, RDP/VPN credentials, network connections, installed apps, SSH keys and user files separately as appropriate. Never publish them. Keep backups private; preserve symlinks. Installer backups are under ~/.local/state/swirldesk/master-backups/<timestamp>/ (changed.json, files/, and possibly home/). Source-copy failures roll back that phase; APT, link and wallpaper operations are not a single transaction. Inspect journal and restore matching old files/manifest/version deliberately. Retain the previous archive. See SESSION_LIFECYCLE.md for portal recovery. If normal logout fails, save work and use the documented recovery path.

Historical release notes remain in CHANGELOG.md; earlier installation instructions are superseded by this document.
