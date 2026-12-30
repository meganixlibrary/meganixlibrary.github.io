---
title: "asusctl"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Asusctl"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 885117
updated: "2026-09-07"
---

# asusctl

**Related articles**

- [ASUS Linux](ASUS_Linux.md)
- [supergfxctl](Supergfxctl.md)

[asusctl](https://archlinux.org/packages/?name=asusctl) allows ROG & TUF laptop owners to control their laptops from a CLI, it supports keyboard control (brightness, RGB and backlight effects), setting a custom charge limit, changing system power profiles, setting custom fan curves and controlling AniMe matrix displays.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [asusctl](https://archlinux.org/packages/?name=asusctl) package or alternatively from a [custom repository](https://wiki.archlinux.org/title/Unofficial_user_repositories#g14).

Some Laptops may require a custom version of [Linux](Kernel.md) for all supported features to work. see [custom kernel](ASUS_Linux.md#custom-kernel) for details.

## Configuration

`asusctl` stores its configuration files in `/etc/asusd`, Aura and AniMe profile files are stored in `/usr/share/asusd` and the `asusd-user` user specific file is `~/.config/rog/rog-user.cfg`.

#### RGB/Keyboard backlight

Supported laptop models are stored in `/usr/share/asusd/aura_support.ron`, if your laptop is not working out of the box then you can add it to this list to see if its supported. See [README.md](https://gitlab.com/asus-linux/asusctl/-/blob/main/rog-aura/README.md?ref%20type=heads) for details.

If you still have no support then you should open an issue on the projects [Gitlab page](https://gitlab.com/asus-linux/asusctl).

#### Custom effects

Defining custom effects is handled by a [systemd](Systemd.md) service and settings are stored at `~/.config/rog/rog-user.cfg`. To make use of custom effects you should enable the `asusd-user.service` [user unit](Systemd/User.md).

> **Note:** This is only necessary if your laptop supports custom effects, predefined effects (such as Pulse, Static and Breathe) should work with no extra steps.

See the `asusd-user` section of the [ASUS Linux manual](https://asus-linux.org/manual/asusctl-manual/) for details.

#### AniMe matrix display

For laptops that have an AniMe matrix display, the settings and options to control it are stored at `~/.config/rog/rog-user.cfg`.

To make use of it under Linux you first need to [enable](Help/Reading.md#control-of-systemd-units) the `asusd-user.service` [user unit](Systemd/User.md).

See the `asusd-user` section of the [ASUS Linux manual](https://asus-linux.org/manual/asusctl-manual/) for details.

## Usage

Issuing the command `asusctl` on its own will output a list of supported options. You can also use subvalues to list options from subcategories, for example `asusctl bios` will list all options from the BIOS subcategory.

When dealing with subcategories, your current setting can be queried by swapping the case of the flag. Uppercase flags make changes, lowercase flags query current setting. For example `asusctl bios -o` will return the current panel overdrive state while `asusctl bios -O true` will set it to enabled.

### Show supported options

The following command is used to display all the options your laptop supports:

```
$ asusctl info --show-supported
```

### Charge limit

Set a battery charge limit with the following:

```
$ asusctl battery limit limit 
```

where *limit* is between 20 and 100.

> **Note:** A charging limit of 75 is suitable for a laptop that is unplugged often. 60 is a good value for one that is left plugged in most of the time

### RGB/Keyboard backlight

Use the following commands to toggle LED modes:

Next mode:

```
$ asusctl aura --next-mode
```

Previous mode:

```
$ asusctl aura --prev-mode
```

### Panel overdrive

If your laptop supports panel overdrive it can be toggled with the following command:

```
$ asusctl armoury set panel_overdrive <1/0>
```

### Power profiles

`Quiet`, `Balanced` and `Performance` modes are supported.

Change power profiles with the following:

```
$ asusctl profile set profile
```

or use the following to cycle through all profiles:

```
$ asusctl profile next
```

You can set a power profile in `/etc/asusd/asusd.ron` if you wish to have one automatically loaded during boot.

> **Note:** Power profile switching requires the [power-profiles-daemon](https://archlinux.org/packages/?name=power-profiles-daemon) package to be running.

### Using the MUX switch

#### Switching to discrete graphics only (MUX switch)

[supergfxctl](Supergfxctl.md) is capable of detecting whether the MUX switch is enabled or not and does not cause the display manager to fail if it is enabled. Using other [Optimus](NVIDIA_Optimus.md) managers with asusctl to control a MUX might cause issues.

Switching to discrete graphics is done with the following command:

```
$ supergfxctl -m AsusMuxDgpu
```

and then rebooting.

#### Switching back to Optimus mode

Switching to Optimus mode is done with the following command:

```
$ supergfxctl -m hybrid
```

and then rebooting.

#### Using the MUX switch with a Wayland client

Switching over to the dGPU should work as normal on Wayland clients however NVIDIA GPU users should consult [NVIDIA#Wayland configuration](NVIDIA.md#wayland-configuration) before trying to switch. NVIDIA GPUs still have some issues running certain applications under Wayland.

## rog-control-center

Many functions of asusctl can be controlled in a GUI, it is packaged as [rog-control-center](https://archlinux.org/packages/?name=rog-control-center) or can be obtained from the [custom repository](https://wiki.archlinux.org/title/Unofficial_user_repositories#g14).

If your laptop has RGB, backlighting effects or an AniMe matrix display then using this tool will drastically improve your ability to control them.

### Custom fan curves

Using rog-control-center it is possible to define custom fan curves for both the CPU and GPU, for each of the supported power profiles.

> **Warning:** This feature seems to be **very** unstable. If, after you enable it, you experience general stuttering, videos dropping frames or other seemingly power related issues you should disable it and leave it off.
