---
title: "Gamepad: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gamepad#Installation"
license: "GFDL-1.3-or-later"
aliases: ["Joy2key"]
categories: ["Input devices", "Gaming"]
revision: 887921
updated: "2026-10-15"
part_of: "Gamepad.md"
---

# Gamepad: Installation

Unless you are using very old joystick that uses [Gameport](https://en.wikipedia.org/wiki/Game_port) or a proprietary USB protocol, you will need just the generic USB Human Interface Device (HID) modules.

For an extensive overview of all joystick related modules in Linux, you can browse a local copy in `/usr/lib/modules/$(uname -r)/build/Documentation/input/joydev/` if you have installed the [linux-docs](https://archlinux.org/packages/?name=linux-docs) package. Alternatively, see [documentation from the latest kernel](https://docs.kernel.org/input/joydev/joystick.html).

Some joysticks need specific modules, such as the Microsoft Sidewinder controllers (`sidewinder`), or the Logitech digital controllers (`adi`). Many older joysticks will work with the simple `analog` module. If your joystick is plugging in to a gameport provided by your soundcard, you will need your soundcard drivers loaded — however, some cards, like the Soundblaster Live, have a specific gameport driver (`emu10k1-gp`). Older ISA soundcards may need the `ns558` module, which is a standard gameport module.

As you can see, there are many different modules related to getting your joystick working in Linux, so everything is not covered here. Please have a look at the documentation mentioned above for details.

## Loading the modules for analogue devices

You need to load a module for your gameport (`ns558`, `emu10k1-gp`, `cs461x`, etc...), a module for your joystick (`analog`, `sidewinder`, `adi`, etc...), and finally the kernel joystick device driver (`joydev`). You can [load the module at boot](../Kernel_module.md#automatic-module-loading), or simply [modprobe](../Kernel_module.md) it. The `gameport` module should load automatically, as this is a dependency of the other modules.

## USB gamepads

You need to get USB working, and then modprobe your gamepad driver, which is `usbhid`, as well as `joydev`. If you use a usb mouse or keyboard, `usbhid` will be loaded already and you just have to load the `joydev` module.

> **Note:** If your Xbox 360 gamepad is connected with the Play&Charge USB cable it will show up in `lsusb` but it will not show up as an input device in `/dev/input/js*`, see [#Xbox 360 controller](specific-devices.md#xbox-360-controller).
