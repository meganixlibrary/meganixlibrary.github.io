---
title: "ASUS ROG G533QS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_ROG_G533QS"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 885110
updated: "2026-09-07"
---

# ASUS ROG G533QS

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (AMD) | `1002:1638` | Yes |
| GPU (NVIDIA) | `10de:249c` | Yes |
| Wi-Fi | `8086:2723` | Yes |
| Ethernet | `10ec:8168` | Yes |
| [Audio](ASUS_ROG_G533QS.md#audio) | `1022:15e3` | Partial |
| Touchpad |  | Yes |
| Bluetooth | `8087:0029` | Yes |

## Audio

### Rear speakers not working/quiet

Add the following [kernel module parameter](Kernel_module.md#setting-module-options):

```
snd-hda-intel model=alc294-lenovo-mic
```

[Install](Help/Reading.md#installation-of-packages) [alsa-tools](https://archlinux.org/packages/?name=alsa-tools), run [hdajackretask](Advanced_Linux_Sound_Architecture.md#reconfiguring-inputoutput-ports).

- Select *Realtek ALC285* from the dropdown menu.
- Check the box marked *Show unconnected pins.*
- Override pin `0x14` with *Internal Speaker (Back)*.
- Override pin `0x19` with *microphone*.
- Override pin `0x1e` with *Internal Speaker (LFE)*.
- Click *Install boot override* and reboot.

## Troubleshooting

### USB-C to video

[Install](Help/Reading.md#installation-of-packages) [asusctl](https://archlinux.org/packages/?name=asusctl) and [supergfxctl](https://aur.archlinux.org/packages/supergfxctl/) (AUR).

[Enable/start](Help/Reading.md#control-of-systemd-units) `asusd.service` `supergfxd.service` `power-profiles-daemon.service`.

```
# supergfxctl -m Dedicated
# echo 0 > /sys/devices/platform/asus-nb-wmi/dgpu_disable
# echo 1 > /sys/bus/pci/rescan
# echo 0 > /sys/devices/platform/asus-nb-wmi/dgpu_disable
```

[Enable/start](Help/Reading.md#control-of-systemd-units) the `asus-notify.service` [user unit](Systemd/User.md).

Add the following [kernel parameters](Kernel_parameters.md) to your [boot loader](Arch_boot_process.md#boot-loader):

```
rd.driver.blacklist=nouveau modprobe.blacklist=nouveau
```

[Autostart](Autostarting.md) the following:

```
xrandr --setprovideroutputsource modesetting NVIDIA-0
xrandr --auto
```
