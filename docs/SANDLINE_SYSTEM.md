# SANDLINE System Monitor

## 1.4.0-test.7 — SANDLINE System Monitor

Baseline: exact SHA256-verified 1.4.0-test.6-HF3 archive. The maintainer reported Firefox now fits (positive live feedback, not separate validation of every theme or SSC security property). PNG Fastfetch and wallpaper retained. Qt live check remains open. GitHub URL could not be opened; no remote HEAD verification or push.

New native GTK3/Cairo on-demand system monitor (`swirl-system`): CPU counter deltas, RAM MemAvailable, physical network RX/TX byte counter deltas, root filesystem usage, selected CPU hwmon/thermal sensor, battery/AC and uptime. 60 bounded samples at approximately one second, graphs reset on reopening, gap for missing data, network graph auto-scales. No logging of telemetry, network calls, background service or autostart. GTK application ID enables single instance in a normal D-Bus session; closing/Escape or switching away from SANDLINE ends the application. Movable floating window, no workspace pinning. SANDLINE Waybar CPU/RAM/disk left-click opens it; right-click retains btop. Overview of native Control Center adds a separate launcher and retains btop. Existing package core already includes GTK3 and python3-gi-cairo; on no-packages upgrades install missing packages manually if needed. Other themes, monitor config, session, greeter, SSC and Firefox unchanged. No writes to /proc or /sys. Network totals include physical interfaces only, no tunnel/bridge double-counting; unsupported sensors show N/A. No CPU/GPU process management. Next: live test system monitor, then TEST 8 music widget.

## Usage / live acceptance

Select SANDLINE, click CPU/RAM/disk in Waybar or open Control Center → Übersicht → SANDLINE Systemmonitor öffnen. Alternatively `swirl-system` from a terminal. `swirl-system --snapshot` prints a local JSON sample (first waits one second); no GTK needed for diagnostics. If GTK/Cairo is missing: `sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-3.0`. Test graphs as workload changes, network traffic, AC unplug/replug, both batteries if present, multiple opens, Escape and theme change. Compare memory to /proc/meminfo, disk to df (reserved blocks can affect percentages), temperature to sensor labels. Physical interface traffic not per-application or internet-only. No fixed graph placement, no autostart, no click to kill processes.


## 1.5.0-test.4 — T-SERIES System Monitor (2026-12-10)
