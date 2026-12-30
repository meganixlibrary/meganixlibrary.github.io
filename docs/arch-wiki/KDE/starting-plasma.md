---
title: "KDE: Starting Plasma"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KDE#Starting_Plasma"
license: "GFDL-1.3-or-later"
aliases: ["KDE4", "KWin"]
categories: ["KDE"]
revision: 888518
updated: "2026-10-22"
part_of: "KDE.md"
---

# KDE: Starting Plasma

A Plasma [Wayland](../Wayland.md) session can be started either using a [display manager](../Display_manager.md), or from the console.

## Using a display manager

> **Tip:** The default [display manager](../Display_manager.md) of the KDE project is [Plasma Login Manager](../Plasma_Login_Manager.md).

- Select *Plasma (Wayland)* to launch a new Plasma session.
- Select *Plasma Mobile* to launch a new Plasma Mobile session.
- Select *Plasma Bigscreen* to launch a new Plasma Bigscreen session.

## From the console

To start a Plasma from a console, run:

```
$ /usr/lib/plasma-dbus-run-session-if-needed /usr/bin/startplasma-wayland
```
