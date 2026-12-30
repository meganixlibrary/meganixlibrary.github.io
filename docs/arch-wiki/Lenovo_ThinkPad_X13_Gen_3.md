---
title: "Lenovo ThinkPad X13 Gen 3"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X13_Gen_3"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 886334
updated: "2026-09-27"
---

# Lenovo ThinkPad X13 Gen 3

**Intel models**

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `04f3:3195` | Yes |
| GPU | `8086:46a6` | Yes |
| Webcam | `5986:2142` | Yes |
| Bluetooth | `8087:0033` | Yes |
| Audio | `8086:51c8` | Yes |
| Wi-Fi | `8086:51f0` | Yes |
| [TPM](Trusted_Platform_Module.md) |  | Untested |

**AMD models**

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `06cb:ce68` | Yes |
| TrackPoint | `0002:000a` | Yes |
| GPU | `1002:1681` | Yes |
| Webcam | `174f:1812` | Yes |
| Audio | `1022:15e3` | Yes |
| Wi-Fi | `17cb:1103` | Yes |
| Bluetooth | `10ab:9309` | Yes |
| [Fingerprint reader](Fprint.md) | `27c6:6594` | Yes |
| [Smartcard](Smartcards.md) reader | `058f:9540` | Yes |
| [TPM](Trusted_Platform_Module.md) |  | Yes |

The **Lenovo ThinkPad X13 Gen 3** [laptop](Laptop.md) was released in 2022. It is available with an Intel or AMD Ryzen CPU. Some models include a fingerprint reader, a [Smartcard](Smartcards.md) reader, and a [WWAN](Mobile_broadband_modem.md) card.

To figure out which model you are using, run `dmidecode -t system` as root: the `Product Name` field starts with 21BN or 21BQ on Intel models and with 21CM or 21CN on AMD models.

## Accessibility

The BIOS offers two modes of operation, *GUI* and *Simple Text*.

The GUI can be navigated to some degree via the keyboard. Use the arrow keys to move the selection and `Space` to activate.

Switching to *Simple Text* can be accomplished by:

- Pressing `Left` to select the sidebar, then `Down` to select *Config*, then `Space` to activate it
- Holding `Down` for two seconds to select the drop-down menu at the very bottom
- Pressing `Left` to change it from *Graphical* to *Simple Text*
- Pressing `F10`, then `Enter` to save and exit

## Firmware

Firmware can be updated using [fwupd](Fwupd.md). The UEFI BIOS can also be updated manually: download the ISO from Lenovo's support page for [Intel](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-x-series-laptops/thinkpad-x13-gen-3-type-21bn-21bq/downloads/ds557719-bios-update-utility-bootable-cd-for-windows-11-10-64-bit-thinkpad-t14s-gen-3-type-21br-21bs-x13-gen-3-type-21bn-21bq) or [AMD](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-x-series-laptops/thinkpad-x13-gen-3-type-21cm-21cn/downloads/ds557680-bios-update-utility-bootable-cd-for-windows-10-64-bit-thinkpad-x13-gen-3-type-21cm-21cn-thinkpad-t14s-gen-3-type-21cq-21cr) models and use [geteltorito](https://aur.archlinux.org/packages/geteltorito/) (AUR) to [flash the BIOS from Linux](Flashing_BIOS_from_Linux.md#bootable-optical-disk-emulation). To check the BIOS version, run

```
$ cat /sys/class/dmi/id/bios_version
```

## Sound

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the sound card to work.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | Yes | No | `XF86WakeUp` |
| `Fn+Esc` | No | Yes | Enables Fn lock |
| `F1` | Yes | Yes | `XF86AudioMute` |
| `F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `F4` | Yes | Yes | `XF86AudioMicMute` |
| `F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `F7` | Yes | Yes | `XF86Display` |
| `F8` | Yes | Yes | `XF86WLAN`³ |
| `F9` | Yes | Yes | `XF86Messenger` |
| `F10` | Yes | Yes | `XF86Go` |
| `F11` | Yes | Yes | `Cancel` |
| `F12` | Yes | Yes | `XF86Favorites` |
| `Fn+Space` | No | Yes | Enables/disables keyboard backlight |
| `Fn+4` | Yes | No | `XF86Sleep`³ |
| `Fn+B` | Yes | No | `Ctrl_L+Break` |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+K` | Yes | No | `Scroll Lock` |
| `Fn+Left` | Yes | No | `Home` |
| `Fn+Right` | Yes | No | `End` |
| `Fn+S` | Yes | No | `Alt_L+Sys_Req` |
| `Fn+End` | Yes | Yes | `Ins` |
| `Fn+L` | No | No | Set power profile to "low-power" (low)⁴ |
| `Fn+M` | No | No | Set power profile to "balanced" (medium)⁴ |
| `Fn+H` | No | No | Set power profile to "performance" (high)⁴ |

1. The key is visible via `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
3. systemd-logind handles this by default
4. To see which profile is active run `cat /sys/firmware/acpi/platform_profile`

## Thunderbolt 4 Dock

The following issues were observed on AMD models with the Lenovo ThinkPad Thunderbolt 4 Dock (40B0).

### Kernel crash on 7.2.x

On kernel 7.2.x, a NULL pointer dereference in `dp_get_panel_mode` (called from `link_set_dpms_off`) can occur when a display stream on the dock's DisplayPort/MST link is torn down, e.g. at boot, on monitor hotplug or when the external monitor flickers. It happens more often on [linux-hardened](https://archlinux.org/packages/?name=linux-hardened), but has also been seen on [linux](https://archlinux.org/packages/?name=linux). The fix, [8fa813b7fd1e](https://git.kernel.org/torvalds/c/8fa813b7fd1e) ("drm/amd/display: Remove sink usage from DPMS"), is part of 7.3; a backport to 7.2.y has been proposed in [drm/amd#5875](https://gitlab.freedesktop.org/drm/amd/-/issues/5875). [linux-lts](https://archlinux.org/packages/?name=linux-lts) is not affected.

### Kernel crash on dock disconnect

A NULL pointer dereference in `tb_dp_dprx_work` can occur when the dock is disconnected, including during reboot, while a DisplayPort tunnel is still waiting for the monitor. The `thunderbolt.dprx_timeout=-1` [kernel parameter](Kernel_parameters.md) makes this much more likely, so avoid it. Fixes are queued for 7.3.

### External monitors flicker

A monitor connected to the dock's DisplayPort output goes through the dock's cascaded MST hub even when it is the only monitor on the dock, and may flicker. Setting the [kernel parameter](Kernel_parameters.md) `amdgpu.dcdebugmask=0x16` fixed it in testing (2560x1440 at 144 Hz, with a second monitor on the laptop's own HDMI port): it disables DSC (`0x4`) and PSR (`0x10`), and additionally display stutter (`0x2`), without which flickering could still be triggered after a period of full CPU load. Disabling stutter slightly increases idle power consumption.

### Wrong EDID after a cold boot

After a cold boot, the dock's MST hub may report its own EDID (`NOVATEK`, 1920x1080) instead of the monitor's, resulting in a mirrored low-resolution output. Unplugging the dock from power for about a minute restores the correct EDID.

## See also

- Specifications: [Intel](https://psref.lenovo.com/syspool/Sys/PDF/ThinkPad/ThinkPad_X13_Gen_3_Intel/ThinkPad_X13_Gen_3_Intel_Spec.pdf), [AMD](https://psref.lenovo.com/syspool/Sys/PDF/ThinkPad/ThinkPad_X13_Gen_3_AMD/ThinkPad_X13_Gen_3_AMD_Spec.pdf)
- [Official service manual](https://download.lenovo.com/pccbbs/mobiles_pdf/t14s_gen3_x13_gen3_hmm_en.pdf)
- Ubuntu certification: [Intel](https://ubuntu.com/certified/202205-30340), [AMD](https://ubuntu.com/certified/202207-30460)
- [Hardware probes](https://linux-hardware.org/?view=computers&type=notebook&vendor=Lenovo&model_like=ThinkPad+X13+Gen+3)
