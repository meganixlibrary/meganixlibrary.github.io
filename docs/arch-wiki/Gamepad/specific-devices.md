---
title: "Gamepad: Specific devices"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gamepad#Specific_devices"
license: "GFDL-1.3-or-later"
aliases: ["Joy2key"]
categories: ["Input devices", "Gaming"]
revision: 887921
updated: "2026-10-15"
part_of: "Gamepad.md"
---

# Gamepad: Specific devices

While most gamepads, especially USB based ones should just work, some may require (or give better results) if you use alternative drivers.

## Dance pads

Most dance pads should work. However some pads, especially those used from a video game console via an adapter, have a tendency to map the directional buttons as axis buttons. This prevents hitting left-right or up-down simultaneously. This behavior can be fixed for devices recognized by xpad via a module option:

```
# modprobe -r xpad
# modprobe xpad dpad_to_buttons=1
```

If that did not work, you can try [axisfix-git](https://aur.archlinux.org/packages/axisfix-git/) (AUR) or patching the `joydev` kernel module (<https://github.com/adiel-mittmann/dancepad>).

## Logitech Thunderpad Digital

Logitech Thunderpad Digital will not show all the buttons if you use the `analog` module. Use the device specific `adi` module for this controller.

## Nintendo Gamecube Controller

Dolphin Emulator has a [page on their wiki](https://wiki.dolphin-emu.org/index.php?title=How_to_use_the_Official_GameCube_Controller_Adapter_for_Wii_U_in_Dolphin) that explains how to use the official Nintendo USB adapter with a GameCube controller. This configuration also works with the Mayflash Controller Adapter if the switch is set to "Wii U".

Steam Input supports the GameCube adapter, but it is not enabled by default since opening it is exclusive with other applications. To enable it anyway, launch Steam with the command line option `-enable-libusb-gamecube`.[\[2\]](https://github.com/libsdl-org/SDL/issues/14682#issuecomment-3700715394)

For other applications, you can use [wii-u-gc-adapter](https://aur.archlinux.org/packages/wii-u-gc-adapter/) (AUR).

## Nintendo Switch Pro Controller and Joy-Cons

These controllers are supported since kernel version 5.16. The Switch Online NES, SNES and N64 controllers are also supported since kernel version 6.12.

### Connect Joy-Cons via Bluetooth

To connect Joy-Cons via Bluetooth:

1. Hold the [SYNC button](https://www.nintendo.com/au/support/articles/joy-con-controller-diagram/) until the LEDs start cycling.
2. Scan for the device using your Bluetooth manager; the Joy-Con will appear as `Joy-Con (L)` or `Joy-Con (R)`.
3. Pair with the device using `bluetoothctl pair Joy-Con_MAC_address`. Do not connect directly as this will not work.
4. After pairing succeeds, connect to the device: `bluetoothctl connect Joy-Con_MAC_address`

> **Note:**
> - Joy-Cons are reported to be unable to reconnect automatically after disconnecting. The pairing is considered failed on the Joy-Con side. To reconnect, remove the device manually with `bluetoothctl remove Joy-Con_MAC_address` and repeat the steps above. See [norech/joycons-experiments](https://github.com/norech/joycons-experiments#appair-joycons) for details.
> - The Joy-Con must be paired before connecting. If connected directly without pairing first, it will leave the Joy-Con stuck in pairing mode.

### Userspace daemon

[joycond-git](https://aur.archlinux.org/packages/joycond-git/) (AUR) is a userspace daemon that provides better integration for Nintendo Switch Controllers. When the daemon is active, Switch controllers placed in a pairing mode (LEDs flashing) can have both their triggers pressed to be paired, and then ready to be used by apps. See [\[3\]](https://github.com/DanielOgorchock/joycond?tab=readme-ov-file#usage).

### Use Joy-Cons as one device

The `hid-nintendo` kernel driver handles two Joy-Cons as two separate devices.

To pair two Joy-Cons together, make sure `joycond` is running and both Joy-Cons are connected. Then, press one trigger on each Joy-Con at the same time.

> **Note:** Steam Input includes native support for combining a pair of Joy-Cons into a single virtual controller, making `joycond` unnecessary. To enable this feature, go to *Settings > Controller > Show Advanced Settings* and enable *Combine Joy-Con Pairs*. Ensure that Steam Input is enabled for the specific game.

### Use positional layout on SDL2 applications

By default, SDL2 maps buttons on Nintendo controllers according to the gamepad's label instead of the button's position. This causes the mapping of the buttons A/B and X/Y to be swapped compared to other controllers. If this is undesirable, set the [environment variable](../Environment_variables.md) `SDL_GAMECONTROLLER_USE_BUTTON_LABELS=0`.

Starting from SDL3, mapping is always positional.[\[4\]](https://github.com/slouken/SDL/blob/main/docs/README-migration.md) Note that [sdl2-compat](https://archlinux.org/packages/?name=sdl2-compat) preserves the old behavior.[\[5\]](https://github.com/libsdl-org/sdl2-compat/blob/ed7e8bd5b169f379d7b1ba57b242657bc3455ebb/src/sdl2_compat.c#L2020-L2024)

### Pro Controller disconnects over Bluetooth with rumble enabled

The Nintendo Pro Controller will randomly disconnect with connected over Bluetooth with rumble enabled. This is caused by a quirk with the device firmware, see [this post](https://github.com/DanielOgorchock/linux/issues/33#issuecomment-2849798054) for details.

To workaround this issue, rename the Bluetooth adapter hostname to `Nintendo` or anything that begins with that substring (e.g. `Nintendo PC` or `NintendoDeck`). [\[6\]](https://github.com/DanielOgorchock/linux/issues/33#issuecomment-2855326528)

## Steam Controller

> **Note:** Kernel 4.18 [provides a kernel driver](https://lore.kernel.org/lkml/20180416122703.22306-1-rodrigorivascosta@gmail.com/) for wired/wireless use of the steam controller as a controller input device without [Steam](../Steam.md).

The [Steam](../Steam.md) client will recognize the controller and provide keyboard/mouse/gamepad emulation while Steam is running. The in-game Steam overlay needs to be enabled and working in order for gamepad emulation to work. You may need to run `udevadm trigger` with root privileges or plug the dongle out and in again, if the controller does not work immediately after installing and running Steam. If all else fails, try restarting the computer while the dongle is plugged in.

If you are using the controller connected via Bluetooth LE, make sure the user is part of the `input` group.

If you cannot get the Steam Controller to work, see [#Steam Controller not pairing or recognized in games (including USB)](troubleshooting.md#steam-controller-not-pairing-or-recognized-in-games-including-usb).

> **Note:** If you do not use the [Steam runtime](../Steam/Troubleshooting.md#steam-runtime), you might actually need to disable the overlay for the controller to work in certain games (Rocket Wars, Rocket League, Binding of Isaac, etc.). Right click on a game in your library, select "Properties", and uncheck "Enable Steam Overlay".

### Basic functionality without Steam

Install the [steam-devices](https://archlinux.org/packages/?name=steam-devices) or [steam-devices-git](https://aur.archlinux.org/packages/steam-devices-git/) (AUR) package to get the required udev rules for this controller.

This seems sufficient for the mouse functionality described above to work when not running a game, and for example some SDL-based games (like Stardew Valley) let you play with with the controller. The functionality will be limited compared to what Steam provides.

### Steam Controller (2015) builtin functions

**Startup functions**

| Key combination | Function |
|---|---|
| `Y+Home` | Enter Bluetooth pairing mode |
| `B+Home` | Connect to the last remembered Bluetooth pairing |
| `Menu+Home` | Cycle between two saved Bluetooth pairings |
| `X+Home` | Enter dongle pairing mode |
| `A+Home` | Connect to the last remembered dongle pairing |
| `View+Home` | Cycle between two saved dongle pairings |
| `Right trigger` + Plug the USB in | Open the controller as an USB storage device for editing the firmware |
| Hold `Home` | Force the controller to turn off |

**Lizard Mode**

| Input | Function |
|---|---|
| `Right trackpad` | `Mouse` |
| `Left Trigger` | `Right Click` |
| `Right Trigger` | `Left Click` |
| `Joystick`, `Left trackpad` | `Arrow keys` |
| `A` | `Enter` |
| `B`, `Menu` | `Escape` |
| `View` | `Tab` |
| `Left Bumper` | `Space` |
| `Joystick click` | `F4` |
| `Left Grip` | `F7` |
| `Right Bumper`, `Right Grip` | `F9` |

### Steam Controller (2026) builtin functions

**Startup functions**

| Key combination | Function |
|---|---|
| `L4+L5+R4+R5+Home` | Enter or exit backpack mode |
| `View+Menu+A+Home` | Enter bootloader mode |
| `B+R1+Home` | Enter Bluetooth mode |
| Keep holding<br>`B+R1+Home` | Enter Bluetooth pairing mode |
| `A+R1+Home` | Connect to puck on slot 1 |
| `A+L1+Home` | Connect to puck on slot 2 |

**Lizard Mode**

| Input | Function |
|---|---|
| `Right trackpad` | `Mouse` |
| `Left Trigger` | `Right Click` |
| `Right Trigger`, `Right trackpad click` | `Left Click` |
| `Left dpad` | `Arrow keys` |
| `Left trackpad` | `Scroll wheel` |
| `A` | `Enter` |
| `B`, `Menu` | `Escape` |
| `View` | `Tab` |

## Xbox 360 controller

Both the wired and wireless (with the *Xbox 360 Wireless Receiver for Windows*) controllers are supported by the `xpad` kernel module and should work without additional packages. Note that using a wireless Xbox 360 controller with the Play&Charge USB cable will not work. The cable is for recharging only and does not transmit any input data over the wire.

It has been reported that the default xpad driver has some issues with a few newer wired and wireless controllers, such as:

- incorrect button mapping. ([discussion in Steam bugtracker](https://github.com/ValveSoftware/steam-for-linux/issues/95#issuecomment-14009081))
- not-working sync. ([discussion in Arch Forum](https://bbs.archlinux.org/viewtopic.php?id=156028))
- all four LEDs keep blinking, but controller works. TLP's USB autosuspend is one sure cause of this issue with wireless controllers. See below for fix.

If you use the [TLP](../TLP.md) power management tool, you may experience connection issues with your Microsoft wireless adapter (e.g. the indicator LED will go out after the adapter has been connected for a few seconds, and controller connection attempts fail, four LEDs keep blinking but controller works). This is due to TLP's USB autosuspend functionality, and the solution is to add the Microsoft wireless adapter's device ID to TLP blacklist (to check device ID to blacklist, run `tlp-stat -u`; for original MS wireless dongle just add `USB_DENYLIST="045e:0719"` to `/etc/tlp.conf`), check [TLP configuration](https://linrunner.de/en/tlp/docs/tlp-configuration.html#usb) for more details.

If you experience such issues, you can use [#xboxdrv](specific-devices.md#xboxdrv) as the default `xpad` driver instead.

In order to connect via Bluetooth, add the following [kernel parameter](../Kernel_parameters.md) `bluetooth.disable_ertm=1`.

If you experience problems with the rumble feature not working in games, it may be necessary to set the environment variable `SDL_JOYSTICK_HIDAPI=0`.

### xboxdrv

> **This article or section is being considered for removal.** **Reason:** The driver portion of xboxdrv is deprecated. (Discuss in [Talk:Gamepad](https://wiki.archlinux.org/title/Talk:Gamepad))

[xboxdrv](https://github.com/xiota/xboxdrv) is an alternative to `xpad` which provides more functionality and might work better with certain controllers. It works in userspace and can be launched as system service.

Install it with the [xboxdrv](https://aur.archlinux.org/packages/xboxdrv/) (AUR) package. Then [start](../Help/Reading.md#control-of-systemd-units)/[enable](../Help/Reading.md#control-of-systemd-units) `xboxdrv.service`.

If you have issues with the controller being recognized but not working in steam games or working but with incorrect mappings, it may be required to modify you configuration as such:

`/etc/default/xboxdrv`
```
[xboxdrv]
silent = true
device-name = "Xbox 360 Wireless Receiver"
mimic-xpad = true
deadzone = 4000

[xboxdrv-daemon]
dbus = disabled
```

Then [restart](../Help/Reading.md#control-of-systemd-units) `xboxdrv.service`.

#### Multiple controllers

*xboxdrv* supports a multitude of controllers, but they need to be set up in `/etc/default/xboxdrv`. For each extra controller, add an `next-controller = true` line. For example, when using 4 controllers, add it 3 times:

```
[xboxdrv]
silent = true
next-controller = true
next-controller = true
next-controller = true
[xboxdrv-daemon]
dbus = disabled
```

Then [restart](../Help/Reading.md#control-of-systemd-units) `xboxdrv.service`.

### Using generic/clone controllers

Some clone gamepads might require a specific initialization sequence in order to work ([Super User answer](https://superuser.com/a/1380235)). For that you should run the following python script as the root user:

```
#!/usr/bin/env python3

import usb.core

dev = usb.core.find(idVendor=0x045e, idProduct=0x028e)

if dev is None:
    raise ValueError('Device not found')
else:
    dev.ctrl_transfer(0xc1, 0x01, 0x0100, 0x00, 0x14)
```

## Xbox Wireless Controller / Xbox One Wireless Controller

### Connect Xbox Wireless Controller with USB cable

This is supported by the kernel and works without any additional packages.

### Connect Xbox Wireless Controller with Bluetooth

#### Update controller firmware via Windows 10

The firmware of the Xbox Wireless Controller used to cause loops of connecting/disconnecting with Bluez. The best workaround is to plug the controller (via a USB cord) to a Windows 10 computer, download the [Xbox Accessories](https://apps.microsoft.com/store/detail/xbox-accessories/9NBLGGH30XJ3?hl=en-us&gl=us) application through the Microsoft Store, and update the firmware of the controller.

#### xpadneo

A relatively new driver which does support the Xbox One S and Xbox Series X|S controller via Bluetooth is called [xpadneo](https://github.com/atar-axis/xpadneo/). In addition to these two models, it has also basic support for the Xbox Elite Series 2 Wireless controller. In exchange for fully supporting just two controllers so far, it enables one to read out the correct battery level, supports rumble (even the one on the trigger buttons - L2/R2), corrects the (sometimes wrong) button mapping and more.

Installation is done using DKMS: [xpadneo-dkms](https://aur.archlinux.org/packages/xpadneo-dkms/) (AUR).

> **Note:** Pairing a new Xbox One S controller for the first time may prove difficult, from not pairing at all to entering a connect/disconnect loop. These problems are described [there](https://github.com/atar-axis/xpadneo/issues/295). The best way to reliably pair the controller is to first pair it in Windows 10. However, this needs be done using the same Bluetooth adapter. A solution is to install a free copy of Windows 10 Evaluation on a Virtual machine (using [QEMU](../QEMU.md) or [VirtualBox](../VirtualBox.md), taking care of the Bluetooth adapter passthrough requirements, *e.g.* as an USB device) using Arch Linux as your host, and pair in Windows 10 first, then do the same again under your Arch Linux system. Then pairing will succeed and there will be no need of further Windows 10 use.

### Connect Xbox Wireless Controller with Microsoft Xbox Wireless Adapter

[xone](https://github.com/medusalix/xone) is a Linux kernel driver for Xbox One and Xbox Series X|S accessories. It serves as a modern replacement for and supersedes xpad and xow. Currently working via wired or with the Microsoft Xbox Wireless Adapter "dongle". Bugfixes for this driver are now being mainted by the [dlundqvist fork](https://github.com/dlundqvist/xone) of the original driver.

Install [xone-dkms](https://aur.archlinux.org/packages/xone-dkms/) (AUR) and, if using the wireless dongle, [xone-dongle-firmware](https://aur.archlinux.org/packages/xone-dongle-firmware/) (AUR). Installation requires a reboot of your system.

> **Note:**
> - The headers corresponding to your kernel are required; see [DKMS#Installation](../Dynamic_Kernel_Module_Support.md#installation).
> - The adapter uses a mt76 based 802.11/15 chipset which can result in interference with other wireless adapters connected to the same system or close by.

#### Controller performs poorly (low polling rate) after being paired

You will need to [update the controller's firmware](https://support.xbox.com/en-US/help/hardware-network/controller/update-xbox-wireless-controller) in Windows using the "Xbox Accessories" app from the Microsoft Store. Theoretically this should be possible with USB passthrough to a Windows virtual machine, but you may need to dual boot to an actual (baremetal) Windows installation for the Xbox Accessories application to see the controller and do the firmware update.

#### Dual boot with Windows

Pairing the controller & adapter in Windows may cause the pairing to be lost in Linux. You will need to re-pair the controller & dongle when you reboot into Linux. This also happens in the other direction — when the controller & dongle are paired in Linux, they will need to be re-paired the next time you want to use them in Windows. This can be avoided by following the instructions for [dual boot pairing](../Bluetooth/pairing.md#dual-boot-pairing).

#### Failure to connect after Suspend and wake on gamepad use.

On some platforms, supending can cause the device to enter a state where it does not respond properly. As the device is recognised by Linux as a bluetooth adapter, it is automatically put into power-off state on suspend, which also disables waking the system from the gamepad. This can be mitigated by use of `btusb.enable_autosuspend=n` on the kernel command line. Note: This will disable power suspend on all other USB Bluetooth adapters on the system.

## PlayStation 3 controller

### Pairing via USB

If you own a PS3 controller and can connect with USB, plug it to your computer and press the PS button. The controller will power up and one of the four LEDs should light up indicating the controller's number.

### Pairing via Bluetooth

Install [bluez](https://archlinux.org/packages/?name=bluez) and [bluez-utils](https://archlinux.org/packages/?name=bluez-utils). Make sure bluetooth is working by following the first five steps of [Bluetooth#Pairing](../Bluetooth/pairing.md) and leave the bluetoothctl command running, then turn on the controller by pressing the middle 'PS' button(all 4 leds should be blinking quickly ~4 hz) and connect to your computer using usb. Lastly, type yes in the bluetoothctl prompt when asked '`Authorize service 00001124-0000-1000-8000-00805f9b34fb (yes/no)`'.

> **Note:** In the latest version of [bluez](https://archlinux.org/packages/?name=bluez) (as of 2024/01/03), the default value for `ClassicBondedOnly` was changed from `false` to `true` for security reasons [\[7\]](https://bugs.launchpad.net/ubuntu/+source/bluez/+bug/2045931/comments/6). This change makes it impossible to pair a Dual Shock 3 controller, as `bluetoothctl` asks for a PIN and cannot proceed. To work around this, set `ClassicBondedOnly` to `false` by adding the following lines in the newly created file at `/etc/bluetooth/input.conf`.
>
> As of 2024-03-09, the default value for `UserspaceHID` has also changed to `true`. While the connection succeeds, controllers can no longer be set into operational mode unless this value is changed to `false`. See [issue #771 on Github](https://github.com/bluez/bluez/issues/771) for more information.
> ```
> [General]
> ClassicBondedOnly=false
> UserspaceHID=false
> ```
>
> Note this solution regress on security. For the details, please refer to [GitHub](https://github.com/bluez/bluez/issues/673#issuecomment-1858431729)

> **Tip:** There are many complicated instructions on the internet on setting up a PS3 controller that require many steps such as compiling and installing qtsixa or sixpair and setting up the controller manually, or patching bluez with some specific patches. None of this is necessary on a modern Linux kernel and after installing bluez-utils.

## PlayStation 3/4 controller

The DualShock 3, DualShock 4 and Sixaxis controllers work out of the box when plugged in via USB (the PS button will need to be pushed to begin). They can also be used wirelessly via Bluetooth.

Steam properly recognizes it as a PS3 pad and Big Picture can be launched with the PS button. Big Picture and some games may act as if it was a 360 controller. Gamepad control over mouse is on by default. You may want to turn it off before playing games, see [#Disable joystick from controlling mouse](configuration.md#disable-joystick-from-controlling-mouse).

### Pairing via Bluetooth

Install the [bluez](https://archlinux.org/packages/?name=bluez) and [bluez-utils](https://archlinux.org/packages/?name=bluez-utils) packages, which includes the *sixaxis* plugin. Then [start](../Help/Reading.md#control-of-systemd-units) the [bluetooth](../Bluetooth.md) service and ensure bluetooth is powered on. If using *bluetoothctl* start it in a terminal and then plug the controller in via USB. You should be prompted to trust the controller in bluetoothctl. A graphical bluetooth front-end may program your PC's bluetooth address into the controller automatically. Hit the PlayStation button and check that the controller works while plugged in.

You can now disconnect your controller. The next time you hit the PlayStation button it will connect without asking anything else.

Alternatively, on a PS4 controller you can hold the share button and the PlayStation button simultaneously (for a few seconds) to put the gamepad in pairing mode, and pair as you would normally.

GNOME's Settings also provides a graphical interface to pair sixaxis controllers when connected by wire.

Remember to disconnect the controller when you are done as the controller will stay on when connected and drain the battery.

> **Note:** If the controller does not connect, make sure the bluetooth interface is turned on and the controllers have been trusted. (See [Bluetooth](../Bluetooth.md))

### Using generic/clone controllers

Using generic/clone Dualshock controllers is possible, however there is an issue that may require to install a patched package. The default Bluetooth protocol stack does not detect some of the clone controllers. The [bluez-ps3](https://aur.archlinux.org/packages/bluez-ps3/) (AUR) package is a version patched to be able to detect them. [bluez-plugins-ps3](https://aur.archlinux.org/packages/bluez-plugins-ps3/) (AUR) is another package that only patch the bluez-plugins may work for some controllers.

## PlayStation 4/5 controller

### Pairing via USB

Connect your controller via USB and press the `PS` button.

### Pairing via Bluetooth

If you want to use Bluetooth mode, hold down the `PS` button and `Share` button together. The white LED of the controller should blink very quickly, and the wireless controller can be paired with your Bluetooth manager.

### Using with Wine

On these controllers, Wine uses hidraw by default (since 8.0), so that Windows applications that support them can use all of their features. Due to this Windows-like behavior, they are not exposed as XInput devices, which prevents them from working in many applications.

To disable this behavior, import the following text file into the Wine registry with [regedit](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#how-do-i-edit-the-wine-registry):

```
Windows Registry Editor Version 5.00
[HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\winebus]
"DisableHidraw"=dword:1
```

Since Wine 9.18, this setting can be controlled from `wine control joy.cpl`.

### Disable touchpad acting as mouse

If using [libinput](../Libinput.md) with [Xorg](../Xorg.md), or if using [Wayland](../Wayland.md), then you can follow [Libinput#Using environment variable](../Libinput.md#using-environment-variable) to disable the touchpad device.

Note that, since the touchpad is just one part of the controller, selecting the input device by vendor and product IDs will not suffice. Instead, consider selecting the device by name.

For a full set of attributes you can use, consult `udevadm info --attribute-walk --name=device_path`, where `device_path` is the path to the device, such as `/dev/input/eventn` or `/dev/input/by-id/identifier`.

To find the device path, you can use a tool such as [evtest](https://archlinux.org/packages/?name=evtest) by just running `evtest`. This command should also print out the name of the device.

Example snippet:

`/etc/udev/rules.d/72-ds4tm.rules`
```
# Disable DS4 touchpad acting as mouse
# USB
ATTRS{name}=="Sony Interactive Entertainment Wireless Controller Touchpad", ENV{LIBINPUT_IGNORE_DEVICE}="1"
# Bluetooth
ATTRS{name}=="Wireless Controller Touchpad", ENV{LIBINPUT_IGNORE_DEVICE}="1"
```

With DualSense controllers, replace the names with `Sony Interactive Entertainment DualSense Wireless Controller Touchpad` and `DualSense Wireless Controller Touchpad`.

Then, [reload udev rules](../Udev.md#loading-new-rules). Reconnect the gamepad to apply changes.

### dualsensectl

[dualsensectl](https://github.com/nowrep/dualsensectl) is a tool that can toggle the lightbar and microphone (and its LED), monitor the battery status, and power off the controller. To use it, [install](../Help/Reading.md#installation-of-packages) [dualsensectl-git](https://aur.archlinux.org/packages/dualsensectl-git/) (AUR).
