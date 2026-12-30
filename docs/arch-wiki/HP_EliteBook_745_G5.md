---
title: "HP EliteBook 745 G5"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_EliteBook_745_G5"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 831005
updated: "2025-04-05"
---

# HP EliteBook 745 G5

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| AMD graphics |  | Yes |
| VGA |  | Yes |
| HDMI |  | Yes |
| Ethernet |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Pointing stick |  | Yes |
| Camera |  | Yes |
| Fingerprint reader |  | No |
| Smart card Reader |  | Yes |
| 4G modem |  | Yes |
| Dock |  | Yes |

## Firmware

The last firmware is mandatory to modify the BIOS parameters. At the moment of writing this entry: 01.09.01 Rev.A. In upgraded BIOS, disable the secure boot to be able to load any [boot loader](Arch_boot_process.md#boot-loader).

From Windows, it is easy to force the UEFI priority: <https://www.rodsbooks.com/refind/installing.html#windows>

Be careful with rEFInd: <https://www.reddit.com/r/archlinux/comments/cgkhop/help_refind_boot_manager_hangs_seconds_after/>

In this specific case, avoid option scanfor internal.

## Kernel options

> **The factual accuracy of this article or section is disputed.** **Reason:** The five year old reddit post offers no explanation on the "recommended" parameters. (Discuss in [Talk:HP EliteBook 745 G5](https://wiki.archlinux.org/title/Talk:HP_EliteBook_745_G5))

System freezes randomly when the proper parameters are not loaded <https://www.reddit.com/r/linuxhardware/comments/afktfv/linux_freezes_and_amd_2500u_chipset/>

Recommended [kernel parameters](Kernel_parameters.md):

```
idle=nomwait amdgpu.gpu_recovery=1 amd_iommu=pt audit_enabled=0
```

## AMD graphics

Use [AMDGPU](AMDGPU.md). To avoid any problem, make sure `amdgpu` has been set as the first module in the [mkinitcpio#MODULES](Mkinitcpio.md#modules) array, e.g. `MODULES=(amdgpu radeon)`. Take care as the original [EFI system partition](EFI_system_partition.md) could have not enough space for amdgpu and radeon modules.

## SmartCard reader

Works perfectly with [ccid](https://archlinux.org/packages/?name=ccid) & [opensc](https://archlinux.org/packages/?name=opensc). Read [Smartcards](Smartcards.md) for more info.

## Function keys

Usual function keys work out of the box. Keyboard Backlight controls work out of the system, so it is perfectly working in Linux. However, rare keys as telephone or calendar are not assigned to anything. You can [remap using udev](Map_scancodes_to_keycodes.md#using-udev). For example, the call key can be remapped as an insert key by creating `/etc/udev/hwdb.d/90-custom-keyboard.hwdb` that contains this:

`/etc/udev/hwdb.d/90-custom-keyboard.hwdb`
```
evdev:atkbd:dmi:bvn*:bvr*:bd*:svn*:pn*:pvr*
 KEYBOARD_KEY_66=insert
```

## Audio

If you have trouble to get audio properly working (e.g. no audio input or no audio output after adjusting volume) and you see errors in the [journal](Systemd/Journal.md):

```
pulseaudio[2299]: Failed to create sink input: sink is suspended.
```

Comment out the following line like this:

`/etc/pulse/default.pa`
```
#load-module module-suspend-on-idle
```
