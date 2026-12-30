---
title: "GPD Win"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GPD_Win"
license: "GFDL-1.3-or-later"
categories: ["GPD"]
revision: 856184
updated: "2025-12-14"
---

# GPD Win

[GPD Win](https://www.indiegogo.com/projects/gpd-win-intel-z8700-win-10-os-game-console-laptop#/) is a small (5.5 inch screen) handheld device. More information about the GPD Win can be found here: <https://hansdegoede.livejournal.com/17445.html>

## Installation

Reboot holding either `Del` or `Esc` to enter BIOS. From the BIOS screen, either change the boot options to prioritize your USB drive or boot from it once.

On the Arch Linux boot option screen, with the first option highlighted, press `e` to edit boot options and add `fbcon=rotate:1` for screen to be rotated correctly.

Remember during installation:

- The storage device is `/dev/mmcblk0pX`
- See [Tablet PC#Screen rotation](Tablet_PC.md#screen-rotation) for the [kernel parameters](Kernel_parameters.md) to add for proper screen rotation.
