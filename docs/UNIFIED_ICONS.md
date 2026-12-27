# Unified icons

Seven themes: FIELD, MATRIX, DEBIAN, GRAPHITE, SANDLINE, T-SERIES and FLIGHTDECK. The public icon builder contains 276 portable base names per theme, three legacy MATRIX path duplicates, 14 named NM status glyphs per theme (one replaces a base name) and three tray glyphs per theme: 2,048 SVGs total, including the original FLIGHTDECK wing. Existing six icon trees are unchanged.

Build into a new empty directory, never directly over an installation:

```bash
python3 tools/icon-builder/build-integrated.py /tmp/swirldesk-icons-new
```

The catalog and original glyph definitions are in tools/icon-builder. The local-aliases.json file is empty in public source; add site-specific aliases in a private working copy only. Their identities must not be published. The complete builder includes the status-overlays catalog. Application and toolkit fallbacks are supported through installed external icon themes.

The native Waybar tray mapping uses theme names (not absolute user paths): Signal_status_icon_1 → swirldesk-tray-chat; Nextcloud → swirldesk-tray-cloud; bitwarden → swirldesk-tray-shield. No generic Electron alias and no fixed nm-applet override. Waybar 0.16 uses the tooltip title for generic Electron IDs; application versions may differ. The app-provided menu/activation is retained by the native tray. Static replacement icons are not guaranteed to convey badges, status or attention.
