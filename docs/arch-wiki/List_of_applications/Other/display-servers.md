---
title: "List of applications/Other: Display servers"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/List_of_applications/Other#Display_servers"
license: "GFDL-1.3-or-later"
categories: ["Applications", "Lists of software"]
revision: 888869
updated: "2026-10-27"
part_of: "List_of_applications/Other.md"
---

# List of applications/Other: Display servers

A display server or window server is a program whose primary task is to coordinate the input and output of its clients to and from the rest of the operating system, the hardware, and each other.

- **Arcan** — A development framework for anything between user interfaces for specialised embedded applications, and a standalone desktop environment.
  <https://arcan-fe.com/> || [arcan](https://aur.archlinux.org/packages/arcan/) (AUR)

- **[Xorg](../../Xorg.md)** — The public, open-source implementation of the [X Window System](https://en.wikipedia.org/wiki/X_Window_System) (commonly X11, or X).
  <https://www.x.org> || [xorg](https://archlinux.org/groups/x86_64/xorg/)

- **[Xephyr](../../Xephyr.md)** — A nested X server that runs as an X application.
  <https://freedesktop.org/wiki/Software/Xephyr/> || [xorg-server-xephyr](https://archlinux.org/packages/?name=xorg-server-xephyr)

- **[XLibre](../../XLibre.md)** — A fork of Xorg that is [tear free](../../Intel_graphics.md#with-the-modesetting-driver-1) by default, supports client isolation and fixes several upstream bugs.
  <https://github.com/X11Libre/xserver/> || [xlibre-xserver](https://aur.archlinux.org/packages/xlibre-xserver/) (AUR)

- **Yserver** — A modern X11 server written from scratch in Rust. Yserver runs real desktop environments, window managers, and applications on GNU/Linux while dropping legacy baggage.
  <https://github.com/joske/yserver> || [yserver](https://aur.archlinux.org/packages/yserver/) (AUR)

- **[Wayland](../../Wayland.md)** — A newer, alternative display server protocol with several [compositors](../../Wayland.md#compositors) to choose from. Its advantages over Xorg are enhanced security features, more efficient handling of modern graphics tasks and active development while retaining compatibility through [Xwayland](../../Wayland.md#xwayland).
  <https://wayland.freedesktop.org/> || [wayland](https://archlinux.org/packages/?name=wayland)
