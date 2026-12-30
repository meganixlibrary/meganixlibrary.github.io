---
title: "KMSCON"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KMSCON"
license: "GFDL-1.3-or-later"
categories: ["Terminal emulators"]
revision: 883397
updated: "2026-08-15"
---

# KMSCON

**Related articles**

- [KMS](Kernel_mode_setting.md)
- [systemd](Systemd.md)

From the project's [git repository](https://github.com/kmscon/kmscon):

Kmscon is a simple terminal emulator based on linux [kernel mode setting](Kernel_mode_setting.md). It is an attempt to replace the in-kernel VT implementation with a userspace console.

Kmscon can function as a drop-in replacement for the in-kernel linux-console. Features include:

- Full vt220 to vt510 implementation.
- Full internationalization support:
  - Kmscon supports printing full Unicode glyphs, including the CJK ones.
  - Kmscon provides internationalized keyboard handling through libxkbcommon, thus allowing it to use the full range of keyboard layouts supported in X keyboard.
- Hardware accelerated rendering.
- Scroll support.
- Mouse/Touchscreen support.
- On screen font resize support, including TTF fonts.
- [Multi-seat](https://www.freedesktop.org/wiki/Software/systemd/multiseat/) capability.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [kmscon](https://archlinux.org/packages/?name=kmscon) package.

## Configuration

Despite its name, [KMS](Kernel_mode_setting.md) is not a hard requirement for kmscon. It supports the following video backends:

- *drm3d* (Linux DRM hardware-rendering backend).
- *drm2d* (Linux DRM software-rendering backend).
- *fbdev* ([Linux framebuffer](https://en.wikipedia.org/wiki/Linux_framebuffer)).

Make sure one of them is available on your system.

Normally, there is a special systemd configuration for *tty1*. To be conservative, you can continue to run the traditional agetty on *tty1* and only run kmscon on some, or all, the other virtual terminals. In case you want to be less conservative, you can run kmscon on *tty1* as well.

To enable kmscon on *ttyX*, [enable](Help/Reading.md#control-of-systemd-units) `kmsconvt@ttyX.service`. As stated in the previous paragraph, *tty1* is unusual in that `getty@tty1.service` is enabled by default. Therefore, it should be [disabled](Help/Reading.md#control-of-systemd-units) before using `kmsconvt@tty1.service`. Also note [logind.conf(5) § OPTIONS](https://man.archlinux.org/man/logind.conf.5#OPTIONS) sets `NAutoVTs` to 6, by default.

> **Note:** If you are using a [display manager](Display_manager.md) such as [SDDM](SDDM.md) or [GDM](GDM.md), [add](Systemd.md#editing-provided-units) `kmsconvt@tty1.service` to the `Conflicts` and `After` fields of the display manager service file.

To enable kmscon on all virtual terminals, [disable](Help/Reading.md#control-of-systemd-units) `getty@.service` and [enable](Help/Reading.md#control-of-systemd-units) `kmsconvt@.service`.

This will make [systemd](Systemd.md) to start kmscon instead of agetty on each VT. More precisely, this will make *systemd-logind* use `kmsconvt@.service` instead of `getty@.service` for new VTs. Additionally, all other systemd units that use `getty@.service` will not be affected by this change.

If kmscon cannot start for whatever reason, this unit will cause `getty@.service` to be started instead. Furthermore, if no VTs are available, this unit will not start anything.

> **Warning:** If you have replaced agetty on all terminals, take care to ensure *kmscon* presents you with a prompt before rebooting your machine, otherwise you may have to recover through a live CD.

> **Tip:** You can [enable](Help/Reading.md#control-of-systemd-units) `getty@tty1.service` and [disable](Help/Reading.md#control-of-systemd-units) `kmsconvt@tty1.service` after enabling kmscon on all virtual terminals: this will allow the user to start a graphical session from the command line on tty1 while enjoying the benefits of kmscon on the remaining terminals.

## Tips and tricks

### Switching VT

The familiar `Alt+Fn` key combination will not change into another VT when the current VT is `kmscon`. Only `Ctrl+Alt+Fn` is working in this circumstances.

### CJK support

Kmscon supports rendering CJK characters through the default font engine [pango](https://archlinux.org/packages/?name=pango). However, [fontconfig](Font_configuration.md) has to be *globally* configured to map the monospace font alias to proper CJK fonts. For Chinese users, the following template is provided and proved to result in satisfactory Chinese characters rendering:

`/etc/fonts/conf.d/99-kmscon.conf`
```
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
<match>
        <test name="family"><string>monospace</string></test>
        <edit name="family" mode="prepend" binding="strong">
                <string>DejaVu Sans Mono</string>
                <string>WenQuanYi Micro Hei Mono</string>
        </edit>
</match>
</fontconfig>
```

Alternatively, we can add the following line to `/etc/kmscon/kmscon.conf` for globally configuring kmscon using the fonts:

`/etc/kmscon/kmscon.conf`
```
font-name=DejaVu Sans Mono, WenQuanYi Micro Hei Mono
font-size=14
```

See [kmscon(1)](https://man.archlinux.org/man/kmscon.1).

You need to have [ttf-dejavu](https://archlinux.org/packages/?name=ttf-dejavu) and [wqy-microhei](https://archlinux.org/packages/?name=wqy-microhei), both available from the official repositories, installed.

### Automatic login

It is possible to login as user *username* automatically without asking for password by adding this to `/etc/kmscon/kmscon.conf`

`/etc/kmscon/kmscon.conf`
```
# Example: Login as user "username" without asking for password
login=/usr/bin/login -p -f username
```

Or as user *root*:

`/etc/kmscon/kmscon.conf`
```
# Example: Login as root in a bash shell without asking for password
login=/usr/bin/bash --login
```

### HiDPI support

You can change font size on the fly with `Ctrl++`, `Ctrl+Shift+=`, `Ctrl+-` shortcuts.

## Troubleshooting

### Broken ssh sessions on remote machines

If the session on remote is behaving weirdly (e.g. arrow key navigation is broken, non-character keys print characters, and the displayed colors are wrong) and invoking tmux on remote results in

`open terminal failed: not a terminal`

use the "`-t`" argument in ssh and redefine the `TERM` variable to something like `xterm-256color` (from `kmscon`).

### Root cannot login

If you cannot login as root, check `/etc/pam.d/` files whether you have enabled `pam_securetty`. You need to disable the `pam_securetty` module by removing or commenting out the corresponding line eg. in `/etc/pam.d/login`.

### Window managers cannot be started from KMS console

Use the `kmscon-launch-gui` wrapper to launch your favourite desktop environment.

### Gnome Session does not start

You need to set the Wayland flag for the terminal. Add `type=wayland` to the `pam_systemd.so` line in `/etc/pam.d/system-login`.

### Problems with switching between Xorg and kmscon

You may want to add `hwaccel` to `/etc/kmscon/kmscon.conf`, if you have problems with switching between [Xorg](Xorg.md) and kmscon. Another possibility would be [editing the systemd service file](Systemd.md#editing-provided-units).

### No audio control

As version 7, if you cannot control the audio, add your user to the `audio` [user group](Users_and_groups.md#group-management). Be aware of the [shortcomings](Advanced_Linux_Sound_Architecture.md#user-privileges) of this choice.

### KMSCON freezes after Vim's :wq

Sometimes the terminal freezes after [vim](Vim.md)'s `:wq`. The terminal is frozen, as if vim is in the process of quitting, and still haven't terminated. Text can be inputted but will not be displayed until you switch to a different tty and then switch back. The issue looks somewhat similar to the issue described at [kmscon display frozen #327638](https://github.com/NixOS/nixpkgs/issues/327638).
