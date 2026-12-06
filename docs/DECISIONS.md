## 2026-12-06: publication and next greeter feature

Promote 1.1.2 runtime unchanged. Do not mix monitor fixes with login manager changes. Existing greetd is a system-wide FIELD tuigreet configuration; future themes should use trusted system-owned profiles and explicit selection, no arbitrary user-owned shell execution as root, no PAM modification, no automatic service restart.

# 1.1.2 decisions

Recover from expected transient errors rather than terminate the watcher. Unrecognized or partial topology remains unmanaged; no forced changes. IPC reconnect is limited to the original instance and 30 seconds of failed reconnection. UI retries capped at three manager attempts per pending operation, and three process starts per Waybar helper invocation. A live process is not proof of visible bars; no claim of root-cause reproduction.

# 1.1.1 decisions — 2026-12-06

- Use real Hyprland workspaces for FIELD, consistent with the three other themes; do not generate or delete compositor workspaces to repair bar display.
- Use Python standard-library restart helper, per-Wayland-display lock and PID file descriptors, TERM and bounded wait; do not start a second bar if the previous one remains alive. Do not restart Waybar on plain Hyprland reload. Preserve user theme and Waybar links.
- Accept only semantically identical JSON FIELD manual fix; no global installer conflict bypass.

# Decisions
- Master preintegrates the released files rather than executing old enable scripts at runtime.
- 1.0.0 final baseline after user-confirmed RC2 upgrade; no claim that fresh APT or full Plasma activation has been validated. Explicitly record outstanding live checks.
- Fresh installation defaults to Debian, generic monitor profiles, no automatic theme or Plasma changes.
- Upgrade preserves local monitor/Hyprland/shell config and runtime state. Unknown managed changes stop before file copies. No deletion of old files.
- Apt uses existing sources by default; optional --enable-backports explicitly authorizes adding official Debian 13 backports; no display-manager changes. Plasma package installation is explicit.
- No fonts, Git history, local state, backups or Python caches. Personal KVM example identifiers replaced with placeholders; home paths made portable. Historical documentation retained where relevant.

- RC2: Preserve existing regular packages/debian.txt on upgrade. Preserve only explicitly mapped, content-identical FIELD icon aliases; unexpected or changed links remain conflicts.

- Global doctor is read-only inventory, not automatic repair; existing component doctors remain responsible for live desktop diagnosis.
- Do not silently normalize symlinks or regenerate historical integration templates against the consolidated tree.

## 2026-12-06: native monitor ownership

Remove xfsettingsd from Hyprland startup and do not apply nwg-displays output settings; native rules only. Retire deckel-based layout profiles; preserve suspend-only policy. Use locally configured hardware descriptions, optional geometry, session-local workspace snapshots and existing theme restore hooks. No personal monitor IDs in source. Exact-version migration for affected protected files, stop on unknown edits. Preserve old local obsolete files when modified. Retain existing Plasma/GTK theme links.
