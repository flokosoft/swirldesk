# Optional Debian 13 Waybar backport

The release attachments contain waybar_0.16.0-1~bpo13+swirldesk1_amd64.deb, corresponding source/package modifications, build records and SHA256 checksums. Not an official Debian backports package. Built from Debian 0.16.0-1 source in a Debian 13 amd64 VM, using Trixie build dependencies. No Testing/Sid binary repositories are required.

Verify the supplied checksums and inspect the simulated APT transaction:
```bash
apt -s install ./waybar_0.16.0-1~bpo13+swirldesk1_amd64.deb
```
Only after reviewing the dependencies and retaining an appropriate rollback package:
```bash
sudo apt install ./waybar_0.16.0-1~bpo13+swirldesk1_amd64.deb
```
Use the normal SwirlDesk Waybar restart helper. Verify `waybar --version`. The library libgps30t64 is a link-time dependency; presence alone does not establish that GPS information is collected. No GPS module is enabled by the supplied SwirlDesk configs.

Rollback on Debian 13, if the original package remains available:
```bash
apt -s install waybar=0.12.0-1 --allow-downgrades
sudo apt install waybar=0.12.0-1 --allow-downgrades
```
Run the second command only after reviewing the first. Restore a saved older theme configuration if required. Official 0.12 ignores the later tray override capability, so static themed app icons are not guaranteed.
