---
title: "2bwm"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/2bwm"
license: "GFDL-1.3-or-later"
categories: ["Stacking window managers"]
revision: 874012
updated: "2026-05-15"
---

# 2bwm

**Related articles**

- [Window manager](Window_manager.md)

From [upstream](https://github.com/venam/2bwm):

A fast floating WM, with the particularity of having 2 borders, written over the XCB library and derived from mcwm written by Michael Cardell. In 2bwm everything is accessible from the keyboard but a pointing device can be used for move, resize and raise/lower.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [2bwm](https://aur.archlinux.org/packages/2bwm/) (AUR) package. Although the installation process can be automatic, if directly building from the AUR, it is highly recommended to read and edit the [config.h](https://github.com/venam/2bwm/blob/master/config.h) file in the source directory.

## Starting

Run `2bwm` with [xinit](Xinit.md).

## Using 2bwm

After the launch of 2bwm, a mouse cursor, a background, and a terminal will be the only thing on the screen (as specified in the [.xinitrc](Xinit.md#xinitrc)). To open a terminal, using the default configuration, hit `Super+Enter`. Use the terminal as desired, for example to start a program with `program_name &`, however it is easier and more convenient to use a menu to launch programs, for instance [dmenu](Dmenu.md) or [9menu](https://aur.archlinux.org/packages/9menu/) (AUR).

### General commands

- `Super+Ctrl+q` – exit 2bwm
- `Super+Ctrl+r` – restart 2bwm
- `Super+w` – start the menu
- `Super+Enter` – start a terminal
- `Super+Arrows` (`+Shift`) – move the cursor (with `Shift` fast).

### Window controls

Using the `Super` key combined with one of the key below on a specific focused window:

- `q` – close window.
- `Tab` or `Shift+Tab` – go to the next window in the current workspace window ring.
- `f` – fix a window, making it visible on all workspaces (toggles).
- `a` – make a window unkillable by `Super+q` (toggles).
- `r` – raise or lower (toggles).
- `i` – iconify (or hide) a window from the display.

### Move, resize and teleport a window

Using the `Super` key combined with one of the key below on a specific focused window:

- `x` – maximize (toggles).
- `m` – maximize vertically (toggles).
- `Shift+m` – maximize horizontally (toggles).
- `Shift+h` (`+Ctrl`) – resize left (with `Ctrl` slow).
- `Shift+j` (`+Ctrl`) – resize down (with `Ctrl` slow).
- `Shift+k` (`+Ctrl`) – resize up (with `Ctrl` slow).
- `Shift+l` (`+Ctrl`) – resize right (with `Ctrl` slow).
- `Home` – grow keeping aspect.
- `End` – shrink keeping aspect.
- `h` (`+Ctrl`) – move left (with `Ctrl` slow)
- `j` (`+Ctrl`) – move down (with `Ctrl` slow)
- `k` (`+Ctrl`) – move up (with `Ctrl` slow)
- `l` (`+Ctrl`) – move right (with `Ctrl` slow)
- `y` – move to the upper left corner of monitor.
- `u` – move to the upper right corner of monitor.
- `b` – move to the lower left corner of monitor.
- `n` – move to the lower right corner of monitor.
- `g` – move to the center of monitor.
- `Shift+y`/`Shift+u`/`Shift+b`/`Shift+n` – move to the left/right/bottom/top while maxvert/maxhor and half max horizontal/vertical.

### Workspaces

- `0`–`9` – go to workspace `n`, 0–9.
- `Shift+n` – send to workspace `n`.
- `c` or `v` – go to next/previous workspace.
- `,` or `.` – move window to previous/next monitor.

### Mouse controls

By holding the `Super` Key, the mouse buttons act as follows:

- Button 1 on a window – move window
- Button 3 on a window – resize window
- Button 3 + `Ctrl` on the desktop – start the menu specified in `config.h`.

Note that all functions activated from the keyboard work on the currently focused window regardless of the position of the mouse cursor. Of course, changing workspaces has nothing to do with the focused window.

You may change the keyboard mappings from `config.h`.

## Tips and tricks

### Get the current workspace number using a script

The following command yields the current workspace:

```
$ xprop -root _NET_CURRENT_DESKTOP | sed -e 's/_NET_CURRENT_DESKTOP(CARDINAL) = //'
```

### Easy to remember outer border colours

A simple trick to remember the meaning of the outer border colours would be by setting, for example, "fixed" to blue, "unkillable" to red, and "fixed + unkillable" to purple. The mix of blue and red create purple!

### Top left squares

Setting `borders[0]` to a negative number will make the outer border turn into a square located in the top-left corner of the full-border. The colours set for the outer borders now stick to the square.

## See also

- [GitHub repository for 2bwm](https://github.com/venam/2bwm)
