---
title: "Keyboard input"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Keyboard_input"
license: "GFDL-1.3-or-later"
aliases: ["Hotkeys", "Keycode", "Keysym", "Scancode"]
categories: ["Keyboard configuration"]
revision: 883358
updated: "2026-08-14"
---

# Keyboard input

**Related articles**

- [Extra keyboard keys](Extra_keyboard_keys.md)
- [Input remap utilities](Input_remap_utilities.md)

Prerequisite for modifying the key mapping is knowing how a key press results in a symbol:

1. The keyboard sends a [scancode](https://en.wikipedia.org/wiki/Scancode) to the computer.
2. The Linux kernel maps the scancode to a **keycode**; see [Map scancodes to keycodes](Map_scancodes_to_keycodes.md).
3. The [keyboard layout](https://en.wikipedia.org/wiki/Keyboard_layout) maps the keycode to a symbol or **keysym**, depending on what [modifier keys](https://en.wikipedia.org/wiki/Modifier_key) are pressed.
   - For the [Linux console](Linux_console.md), see [Linux console/Keyboard configuration](Linux_console/Keyboard_configuration.md).
   - For [Xorg](Xorg.md) and [Wayland](Wayland.md), see [Xorg/Keyboard configuration](Xorg/Keyboard_configuration.md).

Most of your keys should already have a *keycode*, or at least a *scancode*. Keys without a *scancode* are not recognized by the kernel; these can include additional keys from "gaming" keyboards, etc.

In Xorg, some *keysyms* (e.g. `XF86AudioPlay`, `XF86AudioRaiseVolume` etc.) can be mapped to actions (i.e. launching an external application). See [Keyboard shortcuts#Xorg](Keyboard_shortcuts.md#xorg) for details.

In Linux console, some *keysyms* (e.g. `F1` to `F246`) can be mapped to certain actions (e.g. switch to other console or print some sequence of characters). See [Console keyboard configuration#Creating a custom keymap](Linux_console/Keyboard_configuration.md#creating-a-custom-keymap) for details.

## Identifying scancodes

### Using evtest

The most reliable way to obtain a *scancode* is to reference the `MSC_SCAN` [evdev](Xorg.md) event produced when the key is pressed [\[1\]](https://web.archive.org/web/20210620050100/https://askbot.fedoraproject.org/en/question/46201/how-to-map-scancodes-to-keycodes/). There are multiple [evdev API testers](Gamepad/configuration.md#evdev-api), but the most straightforward is [evtest(1)](https://man.archlinux.org/man/evtest.1) from the [evtest](https://archlinux.org/packages/?name=evtest) package:

`# evtest /dev/input/event12`
```
...
Event: time 1434666536.001123, type 4 (EV_MSC), code 4 (MSC_SCAN), value 70053
Event: time 1434666536.001123, type 1 (EV_KEY), code 69 (KEY_NUMLOCK), value 0
Event: time 1434666536.001123, -------------- EV_SYN ------------
```

> **Tip:** If you do not know which event number the device of your interest has, you can run `evtest` without parameters and it will show you a list of devices with their event numbers, then you can enter the needed number.

Use the "value" field of `MSC_SCAN`. This example shows that NumLock has scancode 70053 and keycode 69.

### Using showkey

> **Warning:** Avoid *showkey* in favor of *evtest*. *showkey* will print incorrect scancodes for most keyboards on non-ancient kernels (≥3.0). Also, *showkey* will not (or only by luck) display correct scancodes when you're logged in via a network connection.

The traditional way to get a *scancode* is to use the [showkey(1)](https://man.archlinux.org/man/showkey.1) utility. *showkey* waits for a key to be pressed, or exits if no keys are pressed within 10 seconds. To use *showkey* in a graphical environment you need to run it with root rights (e.g. prepend `sudo` before `showkey`). If it does not work as expected or if you don't have root rights, you should [switch to a virtual console](Keyboard_shortcuts.md#xorg-and-wayland) and run *showkey* there.

Run the following command (`stty` commands are optional):

```
# stty -echo; showkey --scancodes; stty echo
```

and try to push keyboard keys; you should see *scancodes* being printed to the output. If you're in a graphical environment the `stty` commands surrounding the `showkey` command are helpful to suppress the terminal output of keyboard input which would otherwise interfere with the output of *showkey*.

#### Technical background

*showkey* basically works by opening a virtual console (device file), changing the keyboard mode of the virtual console, reading from the virtual console and printing the read characters in different formats (eg. ascii, decimal, hexadecimal). To find a virtual console, *showkey* iterates over six options, skipping pseudoterminals. The first and second being the terminal *showkey* is connected to (1. STDIN file descriptor, 2. controlling terminal) and the third being the active virtual console (/dev/tty0). For example, if showkey is run within a graphical environment it will open the active virtual console (normally /dev/tty7) assuming showkey was run with root rights it needs to read /dev/tty7 because the graphical environment "locked" this console. After opening a virtual console *showkey* will proceed to change the keyboard mode with the KDSKBMODE ioctl call according to the requested output. For --ascii output the keyboard mode isn't changed (*showkey* assumes UNICODE or XLATE mode), for --keycodes output the keyboard mode is changed to MEDIUMRAW and for --scancodes output the keyboard mode is changed to RAW.

When an application like *showkey* reads a virtual console using the RAW keyboard mode and the keyboard is using the HID protocol (most keyboards) the linux kernel will map HID scancodes to linux keycodes to PS/2 set 1 scancodes that are then passed to the application. The translation of HID scancodes to PS/2 set 1 scancodes is probably done because of backwards compatibility with ancient tools that expect PS/2 set 1 scancodes when reading from the console using the RAW keyboard mode. Because of this translation *showkey* will show incorrect scancodes for most keyboards. But even if the keyboard side (normally the motherboard's [keyboard controller](https://wiki.osdev.org/I8042_PS/2_Controller#Translation)) is actually using PS/2 set 1 scancodes, some of those scancodes cannot be used to remap keys unless you use *setkeycodes* which "corrects" them internally (see [this](Map_scancodes_to_keycodes.md#setkeycodes-modifies-user-passed-scancodes) for more details). In contrast *evtest* will show atkbd scancodes instead of PS/2 scancodes for a PS/2 protocol keyboard which can be used for both *setkeycodes* and the udev hardware database to remap keys.

### Using dmesg

> **Note:** This method only identifies unknown keys.

You can get the *scancode* of a key by pressing the desired key and looking at the output of [dmesg](Core_utilities.md#essentials). For example, if you get:

```
Unknown key pressed (translated set 2, code 0xa0 on isa0060/serio0
```

then the *scancode* you need is `0xa0`.

### Using bpftrace (PS/2 only)

> **Note:** This method lets you see raw PS/2 protocol scancodes which you normally do not need. *evtest* shows the more useful driver scancodes (see [Map scancodes to keycodes#setkeycodes modifies user-passed scancodes](Map_scancodes_to_keycodes.md#setkeycodes-modifies-user-passed-scancodes) for more explanation).

To show raw PS/2 scancodes using this method you need to have a non-ancient kernel (≥3.0) that supports eBPF (all modern linux kernels should support it) and have `bpftrace` installed. `bpftrace` needs root rights (e.g. prepend `sudo` before `stdbuf`).

Run the following command (`stty` commands are optional):

```
# stty -echo; stdbuf --output=0 bpftrace -e 'kprobe:input_event /arg1 == 4 && arg2 == 3/ { $n=str(((struct input_dev*)arg0)->name); if (!strncmp($n, "AT ", 3) && strcontains($n, "keyboard") ) { printf("%02x ", arg3); } }'; stty echo
```

and wait until the text `Attaching 1 probe...` appears. You'll then see the raw bytes (scancodes) send from your keyboard while typing. Press `Ctrl+c` to exit the program. The `stty` commands surrounding the `stdbuf` command are helpful to suppress the terminal output of keyboard input which would otherwise interfere with the output of *bpftrace*.

## Identifying keycodes

The Linux keycodes are defined in `/usr/include/linux/input-event-codes.h` (see the `KEY_` variables).

### Identifying keycodes in console

The *keycodes* for [virtual console](Linux_console.md#virtual-consoles) are reported by the [showkey(1)](https://man.archlinux.org/man/showkey.1) utility. *showkey* waits for a key to be pressed and if none are, in a span of 10 seconds, it quits. To execute *showkey*, you need to be in a virtual console, not in a graphical environment. Run the following command:

```
# showkey --keycodes
```

and try to push keyboard keys; you should see *keycodes* being printed to the output.

### Identifying keycodes in Xorg

> **This article or section needs expansion.** **Reason:** xev also reports keysyms. Mention that you need to focus the "Event Tester" window. (Discuss in [Talk:Keyboard input](https://wiki.archlinux.org/title/Talk:Keyboard_input))

> **Note:** The Xorg *keycodes* are incremented by 8 compared to the Linux *keycodes*.[\[2\]](https://gitlab.freedesktop.org/xorg/driver/xf86-input-evdev/-/blob/master/src/evdev.c)

The *keycodes* used by [Xorg](Xorg.md) are reported by a utility called [xev(1)](https://man.archlinux.org/man/xev.1), which is provided by the [xorg-xev](https://archlinux.org/packages/?name=xorg-xev) package. Of course to execute *xev*, you need to be in a graphical environment, not in the console.

With the following command you can start *xev* and show only the relevant parts:

`$ xev | awk -F'[ )]+' '/^KeyPress/ { a[NR+2] } NR in a { printf "%-3s %s\n", $5, $8 }'`
```
38  a
55  v
54  c
50  Shift_L
133 Super_L
135 Menu
```

[Xbindkeys](Xbindkeys.md#identifying-keycodes) is another wrapper to *xev* that reports *keycodes*.

If you press a key and nothing appears in the terminal, it means that either the key does not have a *scancode*, the *scancode* is not mapped to a *keycode*, or some other process is capturing the keypress. If you suspect that a process listening to X server is capturing the keypress, you can try running *xev* from a clean X session:

```
$ xinit /usr/bin/xterm -- :1
```

### Identifying keycodes in Wayland

Although *xev* works through [Xwayland](Wayland.md#xwayland), you can also use [wev](https://archlinux.org/packages/?name=wev) to access keycodes under pure Wayland.

For example, this command lets you retrieve only key names and their UTF-8 equivalent:

```
$ wev | grep 'sym'
```

## Tips and tricks

### Configuration of VIA compatible keyboards

[VIA](https://www.caniusevia.com/) is a program to remap keys directly into compatible keyboards. In case you have one of those, in order for the keyboard to be picked up by the browser and configure it online, you need to add a custom [udev](Udev.md) rule changing the permissions of devices accessed through the *hidraw* driver.

> **Note:** This method might pose a security risk.

[Create](Help/Reading.md#append-add-create-edit) the following [udev rule](Udev.md#introduction-to-udev-rules):

`/etc/udev/rules.d/99-via.rules`
```
ACTION!="remove", KERNEL=="hidraw*", SUBSYSTEM=="hidraw", MODE="0666", TAG+="uaccess", TAG+="udev-acl"
```

Then [reload the rules](Udev.md#loading-new-rules) to take effect.

## See also

- [kbd-project](https://kbd-project.org/) - official website of the showkeys utility
- [Vial](https://get.vial.today/manual/linux-udev.html#device-specific-udev-rules) - VIA standalone program
