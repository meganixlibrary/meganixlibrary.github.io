---
title: "Steam/Game-specific troubleshooting: Games: Wasteland 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Wasteland_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Wasteland 2

If Wasteland 2 immediately exits when you try to launch it there may not be enough system file descriptors available. To increase the descriptor limit, edit `/etc/security/limits.conf` and add the line:

```
* hard nofile 524288
```

Then reboot for the new limit to take effect, Wasteland 2 should now launch and this setting might also fix other games.
