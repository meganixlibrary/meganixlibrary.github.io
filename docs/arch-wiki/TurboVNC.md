---
title: "TurboVNC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TurboVNC"
license: "GFDL-1.3-or-later"
categories: ["Remote desktop", "Servers"]
revision: 814173
updated: "2024-08-08"
---

# TurboVNC

**Related articles**

- [x11vnc](X11vnc.md)
- [TigerVNC](TigerVNC.md)

[TurboVNC](https://www.turbovnc.org/) is a high-performance VNC implementation derived from TightVNC. It provides both VNC server and VNC viewer functionalities. According to the official site, it is better than TigerVNC in multiple aspects [\[1\]](https://turbovnc.org/About/TigerVNC).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [turbovnc](https://aur.archlinux.org/packages/turbovnc/) (AUR) package.

## Running vncserver

Simply runing `vncserver` as the normal user that will later use VNC, and you will be prompted to set a password. Then configure which desktop environment to use in `/usr/bin/xstartup.turbovnc`. For example, edit the file below as root to use KDE plasma:

`/usr/bin/xstartup.turbovnc`
```
exec startplasma-x11
```

You can also use any different file than `/usr/bin/xstartup.turbovnc` with the `-xstartup FILE` option of `vncserver` to avoid modifying the script provided by the package. Then run `vncserver` again to start it, you should see it binds to the port 5901. You should always wrap it in a SSH tunnel as what is done with any other VNC software(see [TigerVNC#Accessing vncserver via SSH tunnels](TigerVNC.md#accessing-vncserver-via-ssh-tunnels)).
