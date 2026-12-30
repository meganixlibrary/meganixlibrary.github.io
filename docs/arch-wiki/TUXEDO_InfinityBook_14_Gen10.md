---
title: "TUXEDO InfinityBook 14 Gen10"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TUXEDO_InfinityBook_14_Gen10"
license: "GFDL-1.3-or-later"
categories: ["TUXEDO"]
revision: 888837
updated: "2026-10-26"
---

# TUXEDO InfinityBook 14 Gen10

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU | `1002:150e` | Yes |
| Ethernet | `1f0a:6801` | Yes |
| Bluetooth |  | Yes |
| SD card reader |  | Yes |
| Audio | `1022:15e3` | Yes |
| Wi-Fi | `8086:2725` | Yes |

See the official [advice](https://www.tuxedocomputers.com/en/Arch-Linux-and-Manjaro-on-TUXEDO-computers.tuxedo) from Tuxedo regarding recommended packages for Arch Linux

## Keyboard backlight

TUXEDO provides a driver for this. It can be installed with [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR).

## Ethernet

The laptop has a built in Motorcomm YT6801 LAN chipset. The package [tuxedo-yt6801-dkms-git](https://aur.archlinux.org/packages/tuxedo-yt6801-dkms-git/) (AUR) provides a [kernel module](Kernel_module.md) for ethernet functionality. It is built from the official [Tuxedo GitLab Repo](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-yt6801).

## Function keys

The function keys should be recognised automatically once [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR) is installed, with an exception for F3. This key could be programmed to run the Tuxedo Control Centre binary or for other purposes

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| Fn+Esc | No | Yes | Toggles Fn lock |
| Fn+F1 | No | Yes | `XF86MonBrightnessDown` |
| Fn+F2 | No | Yes | `XF86MonBrightnessUp` |
| Fn+F3 | Yes | Yes | Open Tuxedo Control Centre |
| Fn+F4 | Yes | No |  |
| Fn+F5 | Yes | No |  |
| Fn+F6 | No | Yes | `XF86AudioMute` |
| Fn+F7 | No | Yes | `XF86LowerVolume` |
| Fn+F8 | No | Yes | `XF86RaiseVolume` |
| Fn+F9 | No | Yes | Toggles display on/off |
| Fn+F10 | No | Yes | `XF86WebCam` |
| Fn+F11 | Yes | Yes | `XF86TouchpadToggle` |
| Fn+F12 | Yes | Yes | `XF86RFKill` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function

## Power management

As advised above by Tuxedo you can [install](Help/Reading.md#installation-of-packages) the official [tuxedo-control-center-bin](https://aur.archlinux.org/packages/tuxedo-control-center-bin/) (AUR) to let it control the fan speed and CPU frequency. The package will create and enable the systemd service `tccd.service`, which is all that is needed for the laptop to activate the power management options chosen.

To change the power management options, and select different profiles according to the battery status (running on battery power or plugged in), a GUI binary `tuxedo-control-center` is provided.

The tool runs as a regular user and uses polkit to talk to the root owned tccd service. For using the `wheel` group to allow a user to access root daemons via polkit create the following file under `/etc/polkit-1/rules.d/49-wheel.rules` and restart polkit afterwards.

```
polkit.addRule(function(action, subject) {
   if (subject.isInGroup("wheel")) {
       return polkit.Result.YES;
   }
});
```

## Troubleshooting

Tuxedo lists a few troubleshooting issues on their device-specific [FAQ](https://www.tuxedocomputers.com/en/FAQ-TUXEDO-InfinityBook-Pro-14-Gen10-AMD.tuxedo)

### Screen flickering

Known internal panel issue on Ryzen AI 300 Series CPUs. If the display is static, constant, rapid flicking occurs.

To resolve, set the following kernel parameter:

```
amdgpu.dcdebugmask=0x410
```

> **Note:** May cause slightly higher idle power draw, since the GPU can no longer use the panel self-refresh shortcut while the display is static. In practice the difference is minor and is the accepted trade-off for eliminating the flicker/freeze.

See the following Framework article for further information: <https://knowledgebase.frame.work/psr-display-flicker-workaround-for-linux-SJTKb7VMl>

### System unresponsive after suspend

When running \`systemctl suspend\` (or using the desktop suspend shortcut) on Kernel 7.1.2, the screen turns black, the fans continue spinning, and the system becomes completely unresponsive. It cannot be resumed and requires a hard power-off.

This is caused by the ethernet driver, as described in [this post](https://bbs.archlinux.org/viewtopic.php?pid=2306878#p2306878). A workaround is to set the devices down before suspending with

```
ip link set dev eno0 down
```

### Keyboard non-functional after resume from suspend

The internal keyboard may not function on resume from suspend, as noted in the FAQ linked above. Below you can find the [kernel parameters](Kernel_parameters.md) required:

```
i8042.reset i8042.nomux i8042.nopnp i8042.noloop
```
