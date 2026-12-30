---
title: "Deepin Desktop Environment"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Deepin_Desktop_Environment"
license: "GFDL-1.3-or-later"
aliases: ["Deepin"]
categories: ["Desktop environments", "Deepin"]
revision: 878623
updated: "2026-06-09"
---

# Deepin Desktop Environment

**Related articles**

- [Desktop environment](Desktop_environment.md)
- [GNOME](GNOME.md)
- [LightDM](LightDM.md)

The [Deepin Desktop Environment](https://www.deepin.org/en/dde/) (DDE) is the desktop environment of the Deepin Linux distribution. It is comprised of the desktop environment, a custom window manager, the control center, a launcher and a dock.

> **Warning:** There are known security vulnerabilities reported by developers of the openSUSE distribution. The openSUSE security team attests Deepin to be "lacking security culture" and does not recommend using the Deepin Desktop Environment[\[1\]](https://security.opensuse.org/2025/05/07/deepin-desktop-removal.html#4-conclusions-about-the-future-of-deepin-in-opensuse).

## Installation

[Install](Help/Reading.md#installation-of-packages) [deepin](https://archlinux.org/groups/x86_64/deepin/) and [deepin-kwin](https://archlinux.org/packages/?name=deepin-kwin) for the basic components for a minimal desktop interface.

Optionally, also install [deepin-extra](https://archlinux.org/groups/x86_64/deepin-extra/) for some extra applications for a more complete desktop environment.

## Starting

### Via a display manager

[LightDM](LightDM.md) is the default display manager for the DDE. Follow [Display manager#Loading the display manager](Display_manager.md#loading-the-display-manager) to start it at boot.

> **Note:** A valid home directory must exist for a user other than root for the greeter to work.

> **Tip:** Change the greeter for DDE's `lightdm-deepin-greeter`; see [LightDM#Greeter](LightDM.md#greeter).

### Via xinit

To use Deepin via [xinit](Xinit.md), you will need to add the following to your .xinitrc file.

`~/.xinitrc`
```
exec startdde
```

## Configuration

### Networking

[NetworkManager](NetworkManager.md) is integrated in the DDE network administration and is installed together. [Enable](Help/Reading.md#control-of-systemd-units) `NetworkManager.service` to use it.

### Customize touchpad gesture behavior

Deepin does not officially support customizing the gesture behaviors, but it is possible to manually change this by editing the configuration file `/usr/share/dde-daemon/gesture.json`.

For instance, if you want to disable tapping gesture activity, set its action to `none`:

`/usr/share/dde-daemon/gesture.json`
```
[
    ...
    {
        "Name": "tap",
        "Direction": "none",
        "Fingers": 3,
        "Action": {
            "Type": "built-in",
            "Action": "none"
        }
    },
    ...
]
```

To apply the changes, reboot your system or log off and log in again.

### Changing default deepin sounds

While this is not officially supported, it is possible to change or even remove the default sounds that are used by Deepin (ex. login sound). Simply replace the sounds in the directory:

```
/usr/share/sounds/deepin/stereo
```

Note: If you simply want to disable the sound effects entirely, it can be done from Deepin's system settings (sound section).

### Changing system language

The environment variable `LANG` of Deepin can be affected by `~/.dde_env`, and it has the highest precedence at the moment, the `/etc/locale.conf` and `$XDG_HOME/.config/locale.conf` will be ignored if this file exists:

`~/.dde_env`
```
# DDE user env file, bash script
export LANG="zh_CN.UTF-8";
export LANGUAGE="";
```

## Troubleshooting

### No background after resuming from standby

Because of the way the NVIDIA driver stores its FBOs [\[2\]](https://devtalk.nvidia.com/default/topic/787748/linux/-nvidia340xx-archlinux64-gnome3-14-the-background-of-desktop-and-lockscreen-mess-after-resume-from-/post/4367179/#4367179), it happens that after resuming from standby the background suddenly disappears, leaving only a white screen with possibly some color noise on it. The bug appears to be fixed in GNOME upstream, but the Deepin desktop environment still has it.

A possible workaround would be restarting the window manager every time the computer resumes from suspension. A way to do that would be to [create](Help/Reading.md#append-add-create-edit) the following systemd service

`/etc/systemd/system/resume@.service`
```
[Unit]
Description=User resume actions
After=suspend.target

[Service]
User=%I
Type=simple
ExecStart=/usr/bin/deepin-wm-restart.sh

[Install]
WantedBy=suspend.target
```

That executes the following script

`/usr/bin/deepin-wm-restart.sh`
```
#!/bin/bash
export DISPLAY=:0
deepin-wm --replace
```

Once those two files are created in the correct directories, make the script [executable](Help/Reading.md#make-executable) and [start/enable](Help/Reading.md#control-of-systemd-units) `resume@user`

### Wireless network does not connect

NetworkManager sets the MAC address generated randomly. This was already enabled by default, to disable it add the following lines to the NetworkManager configuration file.

`/etc/NetworkManager/NetworkManager.conf`
```
[device]
wifi.scan-rand-mac-address=no
```

### Bluetooth Menu does not show up / work

[Start/enable](Help/Reading.md#control-of-systemd-units) `bluetooth.service`. This service is not enabled by default.

### Window shortcuts does not work in dual boot

When home directory is shared in dual boot, `~/.config/kglobalaccels` can lead to strange shortcut behavior and we can try renaming this file to another name.

## Bug reporting

Any bugs related to Arch packaging should be reported in the [bug tracker](https://gitlab.archlinux.org/archlinux/packaging/packages).

Any upstream related bugs should be reported [here](https://github.com/linuxdeepin/developer-center/issues). All the Deepin developers will see the bug reports and solve them as soon as possible.

## See also

- [Official Wiki page](https://wiki.deepin.org/en/Software/Offical_Project/Deepin_Desktop_Environment)
- [Wikipedia article](https://en.wikipedia.org/wiki/Deepin)
- [deepin Github](https://github.com/linuxdeepin)
