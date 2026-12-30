---
title: "General purpose mouse"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/General_purpose_mouse"
license: "GFDL-1.3-or-later"
aliases: ["Console mouse support"]
categories: ["Linux console", "Mice"]
revision: 850262
updated: "2025-10-22"
---

# General purpose mouse

GPM, short for General Purpose Mouse, is a daemon that provides mouse support for Linux virtual consoles.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [gpm](https://archlinux.org/packages/?name=gpm) package. For touchpad support on a laptop, please see [Laptop#Touchpad](Laptop.md#touchpad).

## Configuration

The `-m` parameter precedes the declaration of the mouse to be used. The `-t` parameter precedes the type of mouse. To get a list of available types for the `-t` option, run `gpm` with `-t help`.

```
# gpm -m /dev/input/mice -t help
```

The [gpm](https://archlinux.org/packages/?name=gpm) package needs to be started with a few parameters. These parameters can be recorded by [creating](Help/Reading.md#append-add-create-edit) the file `/etc/conf.d/gpm`, or used when running *gpm* directly. The `gpm.service` includes the parameters for USB mice (`ExecStart=/usr/bin/gpm -m /dev/input/mice -t imps2`).

Obviously, it should be edited, preferably in a [systemd friendly manner](Systemd.md#editing-provided-units), if there is another mouse type, and the service is used.

- For PS/2 mice, the parameters are:
  ```
  -m /dev/psaux -t ps2
  ```
- And IBM Trackpoints need:
  ```
  -m /dev/input/mice -t ps2
  ```

> **Note:** If the mouse has only 2 buttons, pass `-2` to `GPM_ARGS` and second button will perform the paste function.

Once a suitable configuration has been found, [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) the `gpm.service`.

For more information see [gpm(8)](https://man.archlinux.org/man/gpm.8).

### QEMU or VirtualBox

The default mouse emulated by QEMU and VirtualBox has severe problems in both *gpm* and x with positioning and clicking. The position becomes unsynchronized with the host, so there are areas that cannot be hovered over without repeatedly exiting and re-entering the window. Clicks register in a different location than the cursor was showing at.

Both QEMU and VirtualBox solve this problem by providing emulation for a USB tablet, which gives absolute positioning. ([libvirt](https://archlinux.org/packages/?name=libvirt) uses this automatically.)

However, the *gpm* only knows how to use the emulated mouse in relative positioning mode, so these problems remain. Attempting to use other types via `-t` fail to get it working properly.

[gpm-vm](https://aur.archlinux.org/packages/gpm-vm/) (AUR) includes a several year old [pull request](https://github.com/telmich/gpm/pull/23) to add USB tablet support for VirtualBox (which also works under QEMU) and modifies the `gpm.service` file to use it by default.

You may need to change which event is used. (Giving *gpm* the original `-m /dev/input/mice` will not work.) By default:

`/etc/gpm-vm.conf`
```
event="/dev/input/event2"
```

You can determine the event to use by installing [evtest](https://archlinux.org/packages/?name=evtest) and running:

`# evtest`
```
...
/dev/input/event2:      QEMU QEMU USB Tablet
...
```

If you need to give *gpm* additional options, you can set `additional_args` in `/etc/gpm-vm.conf`.

Once a suitable configuration has been found, [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) the `gpm.service`.

## See also

- [Gentoo:GPM](https://wiki.gentoo.org/wiki/GPM)
- [consolation](https://aur.archlinux.org/packages/consolation/) (AUR) Alternative based on libinput
