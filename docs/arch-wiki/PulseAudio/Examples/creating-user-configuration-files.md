---
title: "PulseAudio/Examples: Creating user configuration files"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Creating_user_configuration_files"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Creating user configuration files

System-wide configuration files are located under `/etc/pulse/` while user configuration files are located under `$XDG_CONFIG_HOME/pulse/`, which defaults to `~/.config/pulse/`. For the examples below which modify the user's configuration file it may be necessary to first create the file. This can be done either by copying the system file under `/etc/pulse/` to the user's configuration directory, or by creating a new file that includes it with the syntax `.include /etc/pulse/name`. For simple changes the latter is preferred because the user will not be required to update the file when system-wide defaults change.

## User client configuration file example

`~/.config/pulse/client.conf`
```
.include /etc/pulse/client.conf
# User's directives go here.
```

This syntax works for `default.pa`, `daemon.conf` and `system.pa`, even if the latter makes no sense as a user configuration file.

> **Tip:** Be sure to remove trailing whitespace from strings such as card names that you may have copied from the clipboard.
>
> Errors in such as `Sink alsa_output.pci-0000_03_00.0.analog-stereo         does not exist.` may indirectly indicate such whitespace.
