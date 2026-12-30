---
title: "systemctl(1): Exit status"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemctl.html#Exit%20status"
license: "LGPL-2.1-or-later"
summary: "Control the systemd system and service manager"
part_of: "systemctl.1.md"
---

# systemctl(1): Exit status

On success, 0 is returned, a non-zero failure code otherwise.

`systemctl` uses the return codes defined by LSB, as defined in [LSB 3.0.0](http://refspecs.linuxbase.org/LSB_3.0.0/LSB-PDA/LSB-PDA/iniscrptact.html).

**Table 5. LSB return codes**

| Value | Description in LSB | Use in systemd |
| --- | --- | --- |
| `0` | "program is running or service is OK" | unit is active |
| `1` | "program is dead and `/var/run` pid file exists" | unit *not* failed (used by `is-failed`) |
| `2` | "program is dead and `/var/lock` lock file exists" | unused |
| `3` | "program is not running" | unit is not active |
| `4` | "program or service status is unknown" | no such unit |

The mapping of LSB service states to systemd unit states is imperfect, so it is better to not rely on those return values but to look for specific unit states and substates instead.
