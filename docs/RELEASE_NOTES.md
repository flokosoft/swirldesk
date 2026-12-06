# 1.1.2 — monitor resilience

User-approved publication of the tested 1.1.2 code, without runtime changes. Monitor resilience, workspace restoration, theme restoration and serialized Waybar lifecycle; user confirmed the installed hotfix works. Intermittent MATRIX startup delay not reproducible after reboot; no speculative fix. Fresh APT install, all-theme systematic validation and optional Plasma validation remain open. Greetd remains unchanged.

# 1.1.2 TEST — resilience hotfix

Known 1.1.1 watcher exit path replaced with recoverable errors and bounded IPC reconnection, rotating log and bounded UI retries. Actual original failure not reproduced. No geometry, theme or personal configuration changes. This is a test release; real Waybar/Hyprland validation required.

# 1.1.1 TEST — Waybar hotplug fix

FIELD no longer shows per-monitor persistent placeholders. Shared Waybar restart on recognized dock/mobile changes, using the active config; no SIGUSR2. Same session only, with bounded shutdown wait. No other theme design or geometry changes. User manual fixes confirmed; automated tests are non-graphical; final live verification pending.

# 1.1.0 TEST — Monitor integration

Based on uploaded Git commit plus confirmed local v0.2 migration. Native monitor rules, automatic dock/mobile layout and workspace/theme restoration. See MONITORS.md. No graphical editor for managed layouts; no support for arbitrary topology. No live release installer/GTK/Plasma/real APT verification yet. Do not run historical installer overlays.

# SwirlDesk v1.0.0 — release notes

First consolidated SwirlDesk master baseline: Debian, Graphite, FIELD and MATRIX, with optional Plasma editions for FIELD and MATRIX. All historical MATRIX integrations through 0.9.1 and FIELD Plasma 0.9.3.7 are pre-applied. One installer for fresh/upgrade; protected local configuration, known historical signatures, dry-run, backup journal and RC2 FIELD alias correction. New `swirldesk-doctor` inventories installation without making changes. Source packages deliberately omit bundled fonts, credentials, runtime data and Git history.

RC2 dry-run and real upgrade were reported successful on ThinkPad T14. This final release adds documentation/inventory tooling only, not desktop or installer behavior changes. Fresh real Debian/APT install, full new Plasma activation and final 1.0.0 live upgrade remain pending. Hyprland >=0.53 configuration expected; Plasma tray patch version-sensitive. Waybar 0.12 tray pixmap limits remain. See README and VALIDATION for scope. Review asset rights before public distribution. No GitHub push/tag has been performed by the assistant.
