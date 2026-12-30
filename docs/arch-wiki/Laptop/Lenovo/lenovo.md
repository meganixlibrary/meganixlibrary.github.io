---
title: "Laptop/Lenovo: Lenovo"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Lenovo#Lenovo"
license: "GFDL-1.3-or-later"
aliases: ["Lenovo", "Lenovo IdeaPad S400 Touch", "Lenovo ThinkPad Edge E335", "Lenovo ThinkPad X260", "ThinkPad"]
categories: ["Lenovo"]
revision: 887019
updated: "2026-10-06"
part_of: "Laptop/Lenovo.md"
---

# Laptop/Lenovo: Lenovo

## Battery conservation mode

Battery Conservation Mode is a feature that limits battery charging to 55-60% of its capacity to improve battery life, being most useful when the laptop tends to run on external power much of the time. This works on many Lenovo laptops like IdeaPad and Thinkbook series. To check if your laptop is supported, try to set the battery conservation mode in the Vantage app on Windows. If it works on Windows, it can be enabled or disabled on Linux in the following manner:

- First make sure the `ideapad_laptop` kernel module is loaded, with the `lsmod` command.
- If it is, run the following command as root to enable Battery Conservation Mode:
  ```
  # echo 1 > /sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/conservation_mode
  ```
- A `0` will in turn disable the feature.

> **Note:**
> - Both the presence and implementation of this feature vary by model. Particularly, the name of the folder **VPC2004:00** could differ.
> - If the above does not work on your laptop, you can try a different method described [here](https://forums.linuxmint.com/viewtopic.php?f=49&t=286237#p1583578), which may require some (further) trial and error.

If you use [GNOME](../../GNOME.md) you can install the [Ideapad](https://extensions.gnome.org/extension/2992/ideapad/) extension to get an easy toggle (do not forget to [configure sudo](https://github.com/laurento/gnome-shell-extension-ideapad#additional-required-settings) for it as well).

If you instead use [KDE](../../KDE.md), you can similarly install the [PlasmaVantage](https://store.kde.org/p/2150610) applet to get a toggle (you can also enable [Password-less operation](https://gitlab.com/Scias/plasmavantage#password-less-operation)).

## Special buttons

Some special buttons are not supported by X server due to keycode number limit, and may also not be recognized on [Wayland](../../Wayland.md). Listed below are the two most common ones, but others can be encountered.

| Key combination | Scancode | Keycode |
|---|---|---|
| `Fn+F11` | `0x49` | `374` `KEY_KEYBOARD` |
| `Fn+F12` | `0x45` | `364` `KEY_FAVORITES` |

You can remap unsupported keys so that they can be detected and mapped in X by creating the following configuration:

`/etc/udev/hwdb.d/90-thinkpad-keyboard.hwdb`
```
evdev:name:ThinkPad Extra Buttons:dmi:bvn*:bvr*:bd*:svnLENOVO*:pn*
 KEYBOARD_KEY_45=prog1
 KEYBOARD_KEY_49=prog2
```

> **Note:** `prog1` and `prog2` map to `KEY_PROG1` and `KEY_PROG2` in `/usr/include/linux/input-event-codes.h`. You can use any key code with a defined value less than 255. The keycode hwdb expects is the lowercased text following `KEY_` in the above input event codes header file. eg: `KEY_COFFEE` would be `coffee`.

Then follow the steps at [Map scancodes to keycodes#Using udev](../../Map_scancodes_to_keycodes.md#using-udev).

## BIOS/Firmware update

Lenovo provides updates for firmware and BIOS updates for some of their devices via [fwupd](../../Fwupd.md), supported devices can be found by [searching on the fwupd website](https://fwupd.org/lvfs/search?value=Lenovo)

To update other devices which Lenovo only provides Windows installers, you can manually download the firmware from [Lenovo support website](https://pcsupport.lenovo.com) and install it by following the instructions in [Flashing BIOS from Linux#Lenovo](../../Flashing_BIOS_from_Linux.md#lenovo)

## Advanced UEFI Options

> **Warning:** **DO NOT** change any options without understanding the consequences or you may risk **permanent damage to your device** and potentially **void your warranty**.

Some IdeaPad and Legion models have some of the more advanced UEFI options locked. It may be useful to unlock them. There are a few known methods that may unlock the advanced options.

### Button combination

- Turn off OneKeyBattery mode in BIOS setup, if it is enabled, and save the BIOS settings.
- Power down the laptop.
- Type, with the laptop powered off: `F1` `1` `Q` `A` `Z` `F2` `2` `W` `S` `X` `F3` `3` `E` `D` `C` `F4` `4` `R` `F` `V` `F5` `5` `T` `G` `B` `F6` `6` `Y` `H` `N`.

If you notice the pattern, it is just going down the column from `F1` to the letter in the last keyboard row, from `F1` to `F6`. (You may need to replace some keys accordingly if you got a QWERTZ layout or similar alternative layouts).

- Boot the laptop with `F2` pressed to get into BIOS as usual.

### EFI variable

On some pre-2022 models, you can create an [EFI variable](../../Unified_Extensible_Firmware_Interface.md#uefi-variables), `6ACCE65D-DA35-4B39-B64B-5ED927A7DC7E-cE!` and set it to `1` to enable the advanced options. The userspace [efivar](https://archlinux.org/packages/?name=efivar) can be used to create this variable:

```
# echo 1 > param
# efivar --name '6ACCE65D-DA35-4B39-B64B-5ED927A7DC7E-cE!' --write --datafile=param
# rm param
```

### Patch EFI modules at runtime

The currently unmaintained tool [SmokelessRuntimeEFIPatcher](https://github.com/barlowhaydnb/SmokelessRuntimeEFIPatcher) can be used to patch/inject at runtime. There are several patches provided here: <https://github.com/quanbingyi/SREP-Community-Patches>

For example

- Download or build the SmokelessRuntimeEFIPatcher EFI binary, then store the EFI on the ESP, e.g. `/boot/efi/efi/srep/SREP.efi`
- Find a suitable patch for your firmware in [SREP-Community-Patches](https://github.com/quanbingyi/SREP-Community-Patches), save the patch as `SREP_Config.cfg` in the top-level directory of the ESP, e.g. `/boot/efi/SREP_Config.cfg`.
- Create a [UEFI variable](../../Unified_Extensible_Firmware_Interface.md#uefi-variables) for executing SREP EFI binary.
- Select the SREP boot entry in the UEFI boot menu to run the UEFI setup utilities with the monkeypatched firmware at runtime.

## Enable CPPC

To use the `amd_pstate` driver, [CPPC](https://docs.kernel.org/admin-guide/acpi/cppc_sysfs.html) must be enabled, see [CPU frequency scaling#Scaling drivers](../../CPU_frequency_scaling.md#scaling-drivers) for details on how to enable CPPC.

## Series

### A series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ThinkPad A485 | 2018-12 | Yes | Yes | Yes | Yes | Yes | Yes | [Laptop Mode Tools](../../Laptop_Mode_Tools.md) `runtime-pm` disables Bluetooth |  |

### B series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| B50 | 2015-06-17 | Yes | Yes | Yes | Yes | Untested | Untested |  |  |
| B50-70 | 2015-08-25 | [Yes\*](troubleshooting.md#b50-70) | Yes | Yes | Yes | Yes | Untested |  | See [#B50-70](troubleshooting.md#b50-70) |
| B450 | 2016-07-29 | Yes | Yes | Yes | Yes | – | Untested |  |  |

### C series

See [Chrome OS devices/Chromebook#Hardware comparisons](../../Chrome_OS_devices/Chromebook.md#hardware-comparisons).

### Edge series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ThinkPad Edge E130 | 2013-09-22 | Yes | Yes | Yes | Yes | Yes | Yes | Card reader: Untested |  |
| [ThinkPad Edge E330](../../Lenovo_ThinkPad_Edge_E330.md) | 2015-01-29 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [ThinkPad Edge E335](../Lenovo.md) | 2015-01-29 | Yes | Yes | Yes | Yes | – | Yes |  |  |
| ThinkPad Edge E420s | 2011-04-18 | Yes | Yes | Yes | Yes | Yes | Untested | No: Trackpoint | BIOS update 1.08 fixes spacebar issue. |
| [ThinkPad Edge E430](../../Lenovo_ThinkPad_Edge_E430.md) | 2013-04-07 | Yes | Yes | Yes | Untested | Yes | Untested |  |  |
| [ThinkPad Edge E455](../../Lenovo_ThinkPad_Edge_E455.md) | 2015-04-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad Edge E460 | 2020-03-08 | Yes | Yes | Yes | Yes | Yes | Yes | TouchPad/Trackpoint needs `i8042.noloop i8042.nomux i8042.nopnp i8042.reset` with [libinput](../../Libinput.md). |  |
| ThinkPad Edge E470 | 2020-11-11 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad Edge E530 | – | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| ThinkPad Edge E531 | 2018-02-18 | Yes | Yes | Yes | Yes\* | Yes | Yes |  | \*Wi-Fi only works with [broadcom-wl-dkms](https://archlinux.org/packages/?name=broadcom-wl-dkms) |
| ThinkPad Edge E540 | 2015-08-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad Edge E545 | 2017-08-13 | Yes | Yes | Yes | Yes\* | Untested | Yes |  | \*Wi-Fi only works with [broadcom-wl-dkms](https://archlinux.org/packages/?name=broadcom-wl-dkms) |
| ThinkPad Edge E555 | 2015-06-27 | Yes | Yes | Yes | Yes\* | Untested | Yes |  | \*Wi-Fi needs rate set to 54M with *iwconfig* to fix signal drops |
| ThinkPad Edge E580 | 2018-05-01 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint scanner works with [python-validity-git](https://aur.archlinux.org/packages/python-validity-git/) (AUR) and [additional patch](https://github.com/uunicorn/python-validity/pull/261.diff) |  |

### E series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ThinkPad E485 | 2018-10-01 | Yes | Yes | Yes | Yes | Yes | Yes |  | See [#ThinkPad E485](troubleshooting.md#thinkpad-e485). |
| ThinkPad E585 | 2018-11-01 | Yes | Yes | Yes | Yes | Yes | Yes |  | See [#ThinkPad E585](troubleshooting.md#thinkpad-e585). |
| ThinkPad E595 | 2020-05-24 | Yes | Yes | Yes | Yes | Yes | Yes |  | See [#ThinkPad E595](troubleshooting.md#thinkpad-e595). |
| ThinkPad E15 Gen 2 | 2022-01-10 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  | See [#ThinkPad E15 Gen 2](troubleshooting.md#thinkpad-e15-gen-2). |
| ThinkPad E15 Gen 4 (Intel) | 2023-11-03 | Yes | Yes | Yes | Yes | Yes | Yes |  | See [#ThinkPad E15 Gen 2](troubleshooting.md#thinkpad-e15-gen-2). |
| ThinkPad E14 Gen 2 (Intel) | 2026-07-26 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad E14 Gen 5 (AMD) | 2023-12-14 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad E14 Gen 6 (AMD) | 2026-05-21 | Yes | Yes | Yes | Yes | Yes | Yes, but battery drains fast during s2idle sleep, and S3 is not available | Fingerprint Sensor |  |
| ThinkPad E14 Gen 7 (AMD) | 2025-12-04 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint Sensor |  |
| ThinkPad E14 Gen 7 (Intel) | 2026-03-11 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint Sensor |  |
| ThinkPad E16 Gen 1 (AMD) | 2024-06-26 | Yes | Yes | Yes | Yes | Yes | Yes |  | See [#Thinkpad E16 Gen 1 (AMD)](troubleshooting.md#thinkpad-e16-gen-1-amd) |
| ThinkPad E16 Gen 2 (AMD) | 2024-09-12 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint Sensor |  |
| ThinkPad E16 Gen 3 (AMD) | 2026-01-19 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint Sensor Touchscreen Untested: IR camera | \*IR camera should work with [howdy](https://aur.archlinux.org/packages/howdy/) (AUR) |

### L series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [ThinkPad L380 Yoga](../../Lenovo_ThinkPad_L380_Yoga.md) | 2018-09-21 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad L390 | 2021-03-01 | Yes | Yes | Yes | Yes | Yes | Yes |  | Touchscreen 20NRCTO1WW [partial](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/1849721) with [blacklisting](../../Kernel_module.md#blacklisting) `raydium_i2c_ts` |
| ThinkPad L390 Yoga | 2019-09-05 | Yes | Yes | Untested | Yes | Yes | Untested | Untested: Touchscreen<br>SD card reader | Fingerprint sensor not supported by [libfprint](https://archlinux.org/packages/?name=libfprint), see [\[1\]](https://github.com/nmikhailov/Validity90/issues/47) |
| ThinkPad L420 | 2025-11-05 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: SD card reader | Fingerprint sensor recognized but not supported by [libfprint](https://archlinux.org/packages/?name=libfprint) or [fprintd](https://archlinux.org/packages/?name=fprintd). |
| ThinkPad L430 | 2014-11-23 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad L440 | 2019-01-24 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad L450 | 2019-11-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad L460 | 2019-06-24 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad L470 | 2022-01-24 | Yes | Yes | Yes | Yes | Untested | Yes | Trackpoint, Fingerprint reader, SD Card Reader |  |
| ThinkPad L490 | 2020-12-13 | Yes | Yes | Yes | Yes\* | Yes | Yes\*\* | Untested: Fingerprint reader | \*[RTL8822BE](https://bbs.archlinux.org/viewtopic.php?pid=1980983#p1980983)<br>\*\*[Configure fans](../../Fan_speed_control.md#thinkpad-laptops) to avoid thermal throttling (e.g. [thinkfan](https://aur.archlinux.org/packages/thinkfan/) (AUR)). |
| ThinkPad L520 | 2018-09-01 | Yes | Yes | Yes | Yes | Untested | Untested | Untested |  |
| ThinkPad L530 | 2014-11-23 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad L560 | 2018-12-28 | Yes | Yes | Yes | Yes | Untested | Untested |  |  |
| ThinkPad L13 Yoga | 2026-01-13 | Yes | Yes | – | Yes | Yes | Yes | Untested: Smartcard-Reader | No wired Ethernet onboard, proven to work with "Lenovo USB-C to Ethernet Adapter". Fingerprint scanner doesn't work. |
| ThinkPad L13 Yoga Gen2 | 2021-08-10 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Smartcard-Reader | No: SW_TABLET_MODE Detection (Driver broken [\[2\]](https://bugzilla.kernel.org/show_bug.cgi?id=211741), should be fixed in v6.17[\[3\]](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?h=v6.17-rc3&id=3a807f3ff9eaaeead81576c5a72d226d519a2fe7))<br>To enable Trackpoint and touchpad buttons use the [fix for Elantech touchpads](../../Laptop.md#elantech) |
| ThinkPad L13 Yoga Gen4 | 2025-07-23 | Yes | Yes | Yes | Yes | Yes | Yes | No: SW_TABLET_MODE Detection (Driver broken [\[4\]](https://bugzilla.kernel.org/show_bug.cgi?id=211741), should be fixed in v6.17[\[5\]](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?h=v6.17-rc3&id=3a807f3ff9eaaeead81576c5a72d226d519a2fe7))<br>Untested: Smartcard-Reader<br>Untested: Mobile Networking (LTE) |  |
| ThinkPad L14 Gen1 (Intel) | 2020-09-17 | Yes | Yes | Yes | Yes | Untested | Yes | No: Touchpad physical buttons<br>Trackpoint<br>Untested: MicroSD card reader |  |
| ThinkPad L14 Gen3 (Intel) | 2023-12-23 | Yes | Yes | Yes | Yes | Yes | Yes | Untested:<br>Card Reader,<br>Smartcard Reader |  |
| ThinkPad L14 Gen1 (AMD) | 2021-04-20 | Yes | Yes | Yes | Yes | Yes | Yes | No: Fingerprint reader (No driver available) |  |
| ThinkPad L15 Gen1 (AMD) | 2021-01-30 | Yes | Yes | Yes | Yes\* | Yes | Yes | Fingerprint works with modified firmware at [\[6\]](https://github.com/goodix-fp-linux-dev/goodix-fp-dump), together with the driver [libfprint-goodixtls-55x4](https://aur.archlinux.org/packages/libfprint-goodixtls-55x4/) (AUR). Firmware reverts if laptop is dual booted | `iommu=soft` required for UEFI≤1.13.<br>\* Random disconnections require [disabling power saving in iwlmvm](../../Network_configuration/Wireless/troubleshooting.md#cause-6). |
| ThinkPad L15 Gen2 (AMD) | 2021-07-20 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad L14 Gen2 (AMD) | 2021-07-02 | Yes | Yes | Yes | Yes |  | Yes | No: IR-Camera |  |
| ThinkPad L14 Gen2a (AMD) | 2021-09-06 | Yes | Yes | Yes | Yes | Yes | Partial\* |  | \*No sleep, IRQ86 and IRQ88 consume a lot of CPU. see [on BBS](https://bbs.archlinux.org/viewtopic.php?pid=1991663#p1991663) and [on reddit](https://www.reddit.com/r/AMDLaptops/comments/pdpfaq/lenovo_thinkpad_l14_gen2_amd_linux/). |

### N series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| N200 (3000) | 2007-12-25 | Yes | [Yes\*](troubleshooting.md#n200-3000) | Yes | Yes | Yes | Untested |  |  |

### P series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [ThinkPad P50](../../Lenovo_ThinkPad_P50.md) | 2019-07-18 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint Reader ([libfprint-vfs009x-git](https://aur.archlinux.org/packages/libfprint-vfs009x-git/) (AUR)) |  |
| [ThinkPad P70](../../Lenovo_ThinkPad_P70.md) | 2019-07-20 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested | Fingerprint Reader ([libfprint-vfs009x-git](https://aur.archlinux.org/packages/libfprint-vfs009x-git/) (AUR)) |  |
| [ThinkPad P51](../../Lenovo_ThinkPad_P51.md) | 2018-06-08 | Yes | Yes | Yes | Yes | Yes | Yes | No: TPM, Color calibrator, UEFI flash |  |
| [ThinkPad P52](../../Lenovo_ThinkPad_P52.md) | 2020-03-16 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested |  |  |
| [ThinkPad P1](../../Lenovo_ThinkPad_P1.md) | 2018-12-23 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested |  |  |
| [ThinkPad P1 (Gen 2)](../../Lenovo_ThinkPad_X1_Extreme_(Gen_2).md) | 2019-09-01 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Webcam |  |
| ThinkPad P1 (Gen 3) | 2021-06-24 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Fingerprint reader, TPM |  |
| [ThinkPad P1 (Gen 4)](../../Lenovo_ThinkPad_P1_(Gen_4).md) | 2022-05-04 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: TPM |  |
| ThinkPad P52s | 2019-02-25 | Yes | Yes | Yes | Yes | Yes | Yes | NFC: [No](https://github.com/nfc-tools/libnfc/issues/455)<br>Fingerprint: [No](https://forums.lenovo.com/t5/Linux-Discussion/Thinkpad-T580-Synaptics-Metallica-MIS-Touch-Fingerprint-Reader/m-p/4057745) | Specify `BusID "PCI:0:2:0"` in [xorg.conf](../../Xorg.md#configuration) |
| [ThinkPad P53](../../Lenovo_ThinkPad_P53.md) | 2020-05-02 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested |  |  |
| ThinkPad P53s | 2019-10-28 | Yes | Yes | Yes | Yes | Untested | Untested | Untested: Multi-monitor<br>Card Reader<br>Smartcard Reader<br>Fingerprint |  |
| ThinkPad P73 | 2020-06-10 | Yes | Yes | Yes | Yes | Untested | Untested | No: Multi-monitor<br>Untested: Card Reader<br>Smartcard Reader<br>Fingerprint |  |
| [ThinkPad P43s](../../Lenovo_ThinkPad_P43s.md) | 2020-07-14 | Yes | Yes | Yes | Yes | Untested | Untested | Untested: Smartcard Reader<br>Fingerprint |  |
| [ThinkPad P15s](../../Lenovo_ThinkPad_P15s.md) | 2020-10-27 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Smartcard Reader<br>Fingerprint |  |
| ThinkPad P17 (Gen 1) | 2021-03-12 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested | Untested: Webcam (IR)<br>Card Reader<br>Fingerprint | Graphics tested in Discrete mode only. |
| ThinkPad P14s (AMD) Gen 2 | 2022-02-19 | Yes | Yes | Yes | Yes | Yes | Yes | For better suspend battery usage, set sleep mode in BIOS to Linux. For touchscreen, [append](../../Help/Reading.md#append-add-create-edit) `blacklist raydium_i2c_ts` to `/etc/modprobe.d/unneeded-modules.conf` |  |
| ThinkPad P14s (Intel) Gen 2 | 2024-10-20 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Smartcard Reader |  |
| [ThinkPad P14s Gen 5 AMD](../../Lenovo_ThinkPad_P14s_(AMD)_Gen_5.md) | 2024-11-28 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Smartcard Reader |  |
| [ThinkPad P14s Gen 6 Intel](../../Lenovo_ThinkPad_P14s_(Intel)_Gen_6.md) | 2026-20-01 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested |  |  |
| [ThinkPad P14s Gen 6 AMD](../../Lenovo_ThinkPad_P14s_(AMD)_Gen_6.md) | 2025-11-04 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested |  |  |
| ThinkPad P15v Gen 2 | 2022-07-10 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes | Untested: Smartcard Reader<br>Fingerprint |  |
| ThinkPad P15v (AMD) Gen 3 | 2024-01-15 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Smartcard Reader |  |
| [ThinkPad P16s (AMD) Gen 2](../../Lenovo_ThinkPad_P16s_(AMD)_Gen_2.md) | 2023-10-27 | Yes | Yes | Yes | Yes | Yes | Needs [workaround](../../Lenovo_ThinkPad_P16s_(AMD)_Gen_2.md#hang-on-resume) to prevent hang on suspend/ hibernate | Untested:<br>Smartcard Reader | Firmware updates not available on LVFS yet, check for "BIOS update" on Lenovo's support website using your serial number. |
| [ThinkPad P17 (Gen 2)](../../Lenovo_Thinkpad_P17_(Gen_2).md) | 2022-07-15 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  |  |

### S series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [S20-30](../../Lenovo_S20-30.md) | 2020-06-26 | Yes | Yes | Yes | [Yes\*](../../Lenovo_S20-30.md#wi-fi) | Untested | Yes |  |  |
| S21e-20 | 2015-07-01 | Yes | Yes | – | [Yes\*](troubleshooting.md#s21e-20) | Untested | Yes | Untested: HDMI |  |

### U series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| U31-70 | 2015-10-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |

### V series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| V110-15ISK | 2017-08-31 | Yes | Yes | Yes | Yes | Untested | Yes | Untested:<br>USB3<br>HDMI |  |
| V130-15IKB | 2019-08-11 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| V330-15IKB | 2018-10-01 | Yes | Yes | Yes | Yes | Untested | Yes | No drivers for Validity/Synaptics `06cb:0081` Fingerprint Reader |  |
| V15-IIL | 2022-02-16 | Yes | Yes | – | Yes | Yes | Untested | Touchpad needs `pci=nocrs` in [kernel parameters](../../Kernel_parameters.md) to be detected. |  |
| [V15 G2-ALC](../../Lenovo_V15_G2-ALC.md) | 2022-05-03 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [V15 G3 ABA](../../Lenovo_V15_G3_ABA.md) | 2024-04-19 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |

### W series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ThinkPad W500 | 2020-02-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad W510 | 2017-04-13 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Fingerprint Reader |  |
| ThinkPad W530 | 2018-04-15 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad W540 | 2017-04-09 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad W541 | 2018-08-22 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| ThinkPad W550s | 2018-04-24 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |

### Z series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [ThinkPad Z13](https://wiki.archlinux.org/title/Lenovo_ThinkPad_Z13) | 2022-09-10 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| ThinkPad Z16 | 2022-10-14 | Yes | Yes | – | Yes | Yes | Yes | Finger print reader works | Keyboard needs i8042.direct and i8042.dumbkbd (as of 6.4.12) |
| [ThinkPad Z16 Gen 2](https://wiki.archlinux.org/title/Lenovo_ThinkPad_Z16_Gen_2) | 2024-03-19 | Yes | Yes | – | Yes | Yes | Yes |  |  |

### Helix series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [ThinkPad Helix](../../Lenovo_ThinkPad_Helix.md) | 2016-02-01 | Yes | Yes | – | Yes | Yes | Untested |  |  |
| [ThinkPad Helix 2nd Gen](../../Lenovo_ThinkPad_Helix_2nd_Gen.md) | 2018-04-01 | Yes | Yes | – | Yes | Untested | [Yes\*](../../Lenovo_ThinkPad_Helix_2nd_Gen.md#suspend--resume) | Untested: Pen | \*BIOS update needed |

### IdeaPad series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |  |
|---|---|---|---|---|---|---|---|---|---|---|
| IdeaPad s10-3t | 2012-01-04 | Yes | Yes | [Yes\*](../../Network_configuration/Ethernet.md#broadcom-bcm57780) | [Yes\*](../../Broadcom_wireless.md#broadcom-wl) | Yes | Yes | Accelerometer works with [IAPS](https://github.com/Lyude/iaps) |  |  |
| IdeaPad Y480 | 2014-11-05 | Yes | Yes\* | Yes | Yes | Yes | Yes |  | Fix [audio autodetection](../../Advanced_Linux_Sound_Architecture/Troubleshooting.md#wrong-model-autodetection) with `model=ideapad` |  |
| IdeaPad 120S | 2018-06-18 | Yes | Yes | – | Yes | Yes | Yes |  |  |  |
| [IdeaPad Flex 10](../../Lenovo_IdeaPad_Flex_10.md) | 2015-02-13 | Yes | Yes | – | Yes | Yes | Yes |  |  |  |
| IdeaPad Flex 14 | 2021-05-22 | Yes | Yes | Untested | Yes | Yes | Yes |  |  |  |
| IdeaPad Flex 5 15-IIL05 | 2026-08-10 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Partial\* | Fingerprint reader `06cb:00be` is unsupported in [fprint](../../Fprint.md) | \*CPU throttles to maintain 11-12W power draw under sustained load regardless of power preference |  |
| IdeaPad S100 | 2021-12-30 | Yes | Yes | – | Yes | Untested | Untested |  |  |  |
| IdeaPad S400u | 2014-05-31 | Yes | Yes | Untested | Yes | Untested | Yes |  |  |  |
| [IdeaPad S400 Touch](../Lenovo.md) | 2014-01-23 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |  |
| [IdeaPad U410](../../Lenovo_IdeaPad_U410.md) | 2026-03-18 | Yes | Yes | Yes | Yes | – | Yes |  |  |  |
| IdeaPad U430p | 2015-08-20 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |  |
| IdeaPad Y700 | 2015-12-01 | Yes | [Yes\*](troubleshooting.md#ideapad-y700) | Yes | Yes | Yes | Untested | Trackpad - [buggy](https://unix.stackexchange.com/questions/362165/lenovo-y700-elantech-touchpad-query-0x01-failed) | [Trackpad requires pata_legacy to be blacklisted](https://bugzilla.kernel.org/show_bug.cgi?id=151681) |  |
| IdeaPad Z510 | 2017-05-04 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#set-the-default-sound-card) | Yes | [Yes\*](../../Broadcom_wireless.md#broadcom-wl) | Yes | Yes |  | See [NVIDIA Optimus#Lockup issue (lspci hangs)](../../NVIDIA_Optimus.md#lockup-issue-lspci-hangs) |  |
| IdeaPad Z580 | 2017-01-20 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |  |
| IdeaPad 720s | 2018-04-15 | Yes | Yes | – | Yes | Yes | Yes | Fingerprint reader<br>`06cb:0081` |  |  |
| [IdeaPad 720s (AMD)](../../Lenovo_IdeaPad_720s_(AMD).md) | 2018-02-01 | Yes | Yes | – | [Yes\*](../../Lenovo_IdeaPad_720s_(AMD).md#wireless) | Untested | Untested | Untested: Fingerprint reader |  |  |
| Ideapad 320 | 2018-03-01 | Yes | Yes | Yes | Yes | Yes | Untested | To stop constant annoying messages by AMD-Vi, use `iommu=soft` & `amd_iommu=off` |  |  |
| Ideapad 320-15IKB | 2018-03-01 | Yes | Yes | Yes | Yes | Yes | Yes | [Dead driver project](https://github.com/nmikhailov/Validity90) and little/no hope of Lenovo or Synaptics developing a driver for the fingerprint reader. |  |  |
| Ideapad 330 (AMD) | 2019-02-07 | Yes | Yes | – | Yes | Yes | Untested | `ivrs_ioapic[32]=00:14.0` [kernel parameter](../../Kernel_parameters.md) required to make the Touchpad work. |  |  |
| Ideapad 330S-14IKB | 2019-10-01 | Yes | Yes | Yes | Yes | Untested | Untested | `Firmware Error (ACPI): Could not resolve [^^^GFX0.AFN2], AE_NOT_FOUND (20181213/psargs-503)` log spam requires disabling ACPI (`acpi=off`) or connecting to a charger. |  |  |
| Ideapad N24 | 2018-04-01 | Yes | Yes | Untested | Yes | Untested | Untested |  |  |  |
| Ideapad 3-15ARE05 | 2020-10-27 | Yes | Yes | Untested | Yes | Yes | Yes | Touchpad requires blacklisting `elants_i2c`<br>fingerprint sensor `04f3:0c57` is not supported in [fprint](../../Fprint.md) |  |  |
| IdeaPad 5 14iil05 | 2021-02-20 | Yes | Yes | – | Yes | Yes | Yes |  |  |  |
| IdeaPad 5 15ITL05 | 2020-09-15 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Fingerprint sensor `27c6:55a2` is not supported in [fprint](../../Fprint.md).<br><br>Lenovo's "**Conservation mode**" (battery) can be controlled using [Linux-Conservation-Mode-Utility](https://github.com/liperium/Linux-Conservation-Mode-Utility). |  |  |
| [IdeaPad 5 15are05](../../Lenovo_IdeaPad_5_15are05.md) | 2020-11-09 | Yes | Yes | – | Yes | Yes | Yes | Screen backlight control requires `acpi_backlight=video`<br>fingerprint sensor `27c6:55a2` is not supported in [fprint](../../Fprint.md) |  |  |
| IdeaPad 3 Gaming 15IAH7 | 2026-10-06 | Yes | Yes | Yes | Yes | Yes | Yes | Trackpad randomly shuts down and comes back a minute later |  |  |
| IdeaPad 3 Gaming 15ARH05 | 2021-11-03 | Yes | Yes | Yes | Yes | Yes | Yes | `Fn+Q` appears working but `ideapad_laptop` does not show said changes in `fan_mode`<br>HDMI port does not work properly. See [PRIME](../../PRIME.md) and [NVIDIA](../../NVIDIA.md) and enable the DRM kernel mode setting. |  |  |
| Ideapad 5 Pro 16ACH | 2021-12-13 | Yes | Yes | – | Yes | Yes | Yes | After waking up from hibernation, Wi-Fi sometimes does not work. After waking up from suspension, the system sometimes crashes. | No software control for keyboard backlight, always disabled at boots: `Fn+Space` works. |  |
| [IdeaPad 5 Pro 14ACN6](../../Lenovo_IdeaPad_5_Pro_14ACN6.md) | 2022-04-24 | Yes | Yes | Yes | Yes | Yes | Yes | After waking from suspend, the trackpad may be slow to respond for several minutes. |  |  |
| IdeaPad Flex 5 15alc05 | 2021-12-16 | Yes | Yes | – | Yes | Yes | Untested | Bugginess on 5GHz networks. Test network card via 2.4GHz and 5GHz before installation.<br>Fingerprint sensor `27c6:55b4` is not supported in [fprint](../../Fprint.md). |  |  |
| IdeaPad 5 Pro 14APH10 | 2023-10-20 | Yes | Yes | – | Yes | Yes | Untested | No software control for keyboard backlight, always enabled at boots. `Fn+Space` works.<br>For the `Fn` key to properly work, "FnLock" needs to be enabled by pressing `Fn+Esc`. |  |  |
| [IdeaPad Slim 3 16ABR8](../../Lenovo_IdeaPad_Slim_3_16ABR8.md) | 2023-12-16 | Yes | Yes | – | Yes | Yes | Yes | Fingerprint needs [libfprint-2-tod1-goodix](https://aur.archlinux.org/packages/libfprint-2-tod1-goodix/) (AUR) |  |  |
| IdeaPad 5 Pro 16ARP8 | 2024-01-17 | Yes | Yes | – | Yes | Yes | Untested | Sleep currently needs `acpi.prefer_microsoft_guid=1` as a [Kernel parameters](../../Kernel_parameters.md) and some BIOS parameters thinkering |  |  |
| IdeaPad 5 Pro 14AHP9 | 2024-09-29 | Yes | Yes | – | Yes | Yes | Often reboots after wake from suspend |  |  |  |
| IdeaPad 5 Pro 14ARH7 | 2023-12-01 | Yes | Yes | Yes | Yes | Yes | Yes | Sometimes begins to stutter and then freezes; WiFi sometimes loses connection and can't reconnect |  |  |
| [IdeaPad L3 (15IML05)](../../Lenovo_IdeaPad_L3_(15IML05).md) | 2024-04-26 | Yes | Yes | Yes | Yes | Yes | Yes | Throttling can be fixed with [thermald](../../CPU_frequency_scaling.md#thermald). fn_lock with `/sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/fn_lock` , See [#Battery conservation mode](lenovo.md#battery-conservation-mode). |  |  |
| [IdeaPad 5i 16IRU9](../../Lenovo_IdeaPad_5i_(16IRU9).md) | 2024-11-25 | Yes | Yes | – | Yes | Yes | Yes | After waking from hibernation, the system is unresponsive for approximately 30 seconds. |  |  |
| [IdeaPad Gaming 3 15ACH6](../../Lenovo_IdeaPad_Gaming_3.md) | 2026-05-12 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |  |
| IdeaPad 1 15IAU7 | 2025-07-06 | Yes | Yes | – | Yes | Yes | Yes |  |  |  |
| IdeaPad Slim 3 15ABR8 | 2025-07-20 | Yes | Yes | – | Yes | Yes | Yes | See [Lenovo IdeaPad Slim 3 16ABR8#Keyboard](../../Lenovo_IdeaPad_Slim_3_16ABR8.md#keyboard) for post-suspend keyboard issues. |  |  |
| IdeaPad 5 Pro 16APH8 | 2025-04-09 | Yes | Yes | – | Yes | Yes | Yes | The display is locked at 60Hz due to a `[drm] DisplayID checksum invalid, remainder is xxx` EDID error. [This guide](https://github.com/AVAM16/lenovo-ideapad-pro-5-16-16APH8-120hz-fix) should be followed to unlock the 120Hz refresh rate option. |  |  |
| IdeaPad 5 2-in-1 16AHP9 | 2025-08-23 | Yes | Yes | – | Yes | Yes | Untested |  |  |  |
| IdeaPad Slim 5 14IMH9 | 2025-09-07 | Yes | Yes | – | Yes | Yes | Yes |  |  |  |
| IdeaPad 1 15AMN7 | 2025-09-07 | Yes | Yes | – | Yes | Yes | Yes |  |  |  |
| IdeaPad Pro 5i 14IAH10 | 2025-09-13 | Yes | Yes | – | Yes | Yes | Yes | Issues with Wi-Fi 7 Intel BE200 card (commonly reported on other forums) when resuming from suspend. The device disappears and a reboot is needed to fix it. Resolved by disabling D3cold<br>`# echo 0 > /sys/bus/pci/devices/0000:01:00.0/d3cold_allowed` |  |  |
| [IdeaPad Slim 3 14ABR8](../../Lenovo_IdeaPad_Slim_3_14ABR8.md) | 2026-03-21 | Yes | Yes | – | Yes | Yes | Yes |  | Fingerprint can enroll but not verify |  |

### Legion series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Legion Y520 | 2020-10-06 | Yes | Yes | Yes | Yes | Yes | Yes | SD card (Flaky) | Possible [CPU throttling](https://unix.stackexchange.com/questions/491944/cpu-temperatures-in-linux-throttling-or-wrong-reading). Fan control [works perfectly as intended](https://odintdh.itch.io/extremecooling4linux) |
| Legion Y730 | 2019-09-12 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: USB-C | Disable nouveau with `module_blacklist=nouveau` or `nouveau.modeset=0` |
| [Legion Y7000P-1060](https://linux-hardware.org/index.php?computer=af3a4bc1494f) | 2019-09-27 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Mini DisplayPort | No fan control. |
| Legion Y540 | 2020-02-01 | Yes | Yes | Yes | Yes | Yes | Yes |  | Hibernation [requires](../../Power_management/Suspend_and_hibernate.md) `intel_lpss_pci` in [initramfs](../../Arch_boot_process.md#initramfs). No fan control with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux). |
| Legion Y545 | 2020-05-01 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Mini DisplayPort |  |
| Legion 5 | 2020-11-05 | Yes | Yes | Yes | Yes | Yes | Yes |  | Brightness control might require to be [explicitly enabled](https://askubuntu.com/questions/70552/cant-adjust-brightness-on-my-msi-vr420-laptop/104803#104803). Fan control and changing power profiles using Fn+Q with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux). |
| Legion 5i | 2020-08-15 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: USB-C | Brightness control might require to be [explicitly enabled](https://askubuntu.com/questions/70552/cant-adjust-brightness-on-my-msi-vr420-laptop/104803#104803). Fan control and changing power profiles using Fn+Q with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux). |
| Legion 5Pi | 2020-08-11 | Yes | Yes | Yes | Yes | Untested | Yes | Untested: HDMI | Brightness control might require to be [explicitly enabled](https://askubuntu.com/questions/70552/cant-adjust-brightness-on-my-msi-vr420-laptop/104803#104803). Fan control and changing power profiles using Fn+Q with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux). |
| Legion 5 Slim | 2026-01-21 | Yes | Yes | Untested | Yes | Yes | Yes | Untested: SD card headphone jack |  |
| Legion 5 17IMH05 | 2026-06-06 | Yes | Yes | Yes | Yes | Yes | Yes | Headphone jack, SD card reader, HDMI, screen brightness, touchpad, USB-C | NVIDIA GPU can be fully powered down to conserve energy. If not, [nvidia-open](https://archlinux.org/packages/?name=nvidia-open) driver works well with correct power management. Power usage is as in Windows, or slightly better in idle mode. |
| [Legion 7i](../../Lenovo_Legion_7i.md) | 2020-08-02 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: HDMI<br>NVIDIA GPU . Fan control with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux). |  |
| Legion 7 | 2020-11-13 | Yes | Yes | Yes | Yes | Yes | Yes |  | RGB keyboard can be controlled with [openrgb-git](https://aur.archlinux.org/packages/openrgb-git/) (AUR). 165Hz edid export error screen size. Fan control with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux). |
| Legion Slim 7 2022 | 2023-02-07 | Yes | Partial | – | Yes | Yes | Yes | No: Elan Fingerprint `04f3:0c4b` | Audio through headphone jack works, but not through speakers due to missing quirks for amplifier chipset (6.1.9-1 kernel). Fan control with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux). |
| Legion 5 Pro | 2021-07-21 | Yes | Yes | Yes | Yes | Yes | Cannot see CPU temperature or control fans on some models, but works with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux) | RGB keyboard can be controlled with [l5p-kbl](https://github.com/imShara/l5p-kbl). | Wi-Fi adapter requires [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) and erratic Wi-Fi latency may benefit from disabling power saving features. |
| Legion Y7000 2019 PG0 | 2022-06-18 | Yes | Yes | Yes | Yes | Yes | Yes | Untested: Mini DisplayPort<br>HDMI | Hibernation [requires](../../Power_management/Suspend_and_hibernate.md) `intel_lpss_pci module` in [initramfs](../../Arch_boot_process.md#initramfs) |

### LOQ series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| LOQ 15IRH8 | 2024-08-30 | Yes | Yes | Untested | Yes | Yes | Yes | Untested: HDMI | Some keyboard shortcuts require the `ideapad_laptop` module. Fan control and power management with [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux). |
| [LOQ 15ARP9](../../Lenovo_LOQ_15ARP9.md) | 2025-09-25 | Yes | Yes | Yes | Yes | Yes | Yes\* |  | \* Power management requires configuration. See [Lenovo LOQ 15ARP9#Firmware](../../Lenovo_LOQ_15ARP9.md#firmware).<br>Performance mode can be toggled between Quiet/Balanced/Performance through with Fn+Q shortcut. This and other keyboard shortcuts require the `ideapad_laptop` module. |
| LOQ 16APH8 | 2026-01-31 | Yes | Yes | Yes | Yes | Yes | Yes\* |  | \* For Power management, the same conditions apply as for the 15ARP9.<br>The fix mentioned for suspension in [Lenovo LOQ 15ARP9#Suspend](../../Lenovo_LOQ_15ARP9.md#suspend) also works for the 16APH8. |
| [LOQ 15IAX9E](../../Lenovo_LOQ_15IAX9E.md) | 2026-06-11 | Yes | Yes | Yes | Yes | Yes | Yes\* |  | \* Hibernation seems to be broken.<br>Performance modes can be toggled using Fn+Q or echoing into `/sys/firmware/acpi/platform_profile`. Fan cannot be controlled. |

### Nano series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [ThinkPad X1 Nano](../../Lenovo_ThinkPad_X1_Nano.md) | 2022-04-13 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Untested: Fingerprint Reader |  |
| [ThinkPad X1 Nano (Gen 2)](../../Lenovo_ThinkPad_X1_Nano_(Gen_2).md) | 2022-10-17 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Untested: Fingerprint Reader |  |

### ThinkBook series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ThinkBook 13s Gen 2 AMD | 2021-05-09 | Yes | Yes | – | Yes | Yes | Yes | Untested: Fingerprint |  |
| ThinkBook 13s Gen 2 Intel | 2021-04-16 | Yes\* | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | No: Fingerprint | \*[modesetting](../../Intel_graphics.md#installation) fixes browser freezes<br>internal mic [requires custom topology](https://github.com/thesofproject/linux/issues/2460#issuecomment-779212719) |
| ThinkBook 13s Gen 3 AMD | 2024-06-24 | Yes | Yes | – | Yes | Yes | Yes | No: Fingerprint | See [#Battery conservation mode](lenovo.md#battery-conservation-mode) |
| ThinkBook 14p Gen 2 ACH (AMD) | 2022-07-02 | Yes | Yes | – | Yes | Yes | Yes | No: Elan Fingerprint `04f3:0c4b` | See [DSDT Patch](https://gist.github.com/Kingtous/9b20742899d7a0bfbd82d0eb43fa412b) to enable S3 suspend |
| ThinkBook 14 Gen 3 ACL (AMD) | 2021-11-17 | Yes | Yes | Yes | Yes | Yes | Yes | No: Elan Fingerprint `04f3:0c4b` |  |
| ThinkBook 15 Gen 2 ITL | 2022-05-23 | Yes | [Yes\*](troubleshooting.md#n200-3000) | Yes | Yes | Yes | Yes | Probably works: [Elan Fingerprint](https://gitlab.freedesktop.org/libfprint/libfprint/-/merge_requests/356) | See [#Battery conservation mode](lenovo.md#battery-conservation-mode) |
| ThinkBook 15 Gen 2 AMD | 2021-02-22 | Yes | Yes | Yes | Yes | Yes | Yes | No: Elan Fingerprint `04f3:0c4b` | See [#Battery conservation mode](lenovo.md#battery-conservation-mode) |
| ThinkBook 16p Gen 2 AMD | 2021-12-06 | Yes | Yes | – | Yes | Yes | Yes | No: Elan Fingerprint `04f3:0c4b` |  |
| ThinkBook 16p Gen 4 Intel | 2022-09-22 | Yes | Yes | Yes | Yes | Yes | Yes | – | Use the *modesetting* Intel driver (see [Intel graphics#Installation](../../Intel_graphics.md#installation)) |
| ThinkBook 13x Gen 2 | 2023-05-20 | Yes | Partial | – | Yes | Yes | Yes | Untested: Fingerprint | Audio through headphone jack works, but not through speakers due to missing quirks for amplifier chipset (6.2.0 and 6.3.3 kernel). |
| ThinkBook 14 G5+ IRH | 2023-08-03 | Yes | Yes | Yes | Yes | Yes | Yes | – | See [#Battery conservation mode](lenovo.md#battery-conservation-mode) |
| ThinkBook 14 G6+ AHP | 2024-01-29 | Yes | Yes | Yes | Yes | Yes | Yes | Fn key for brightness controller and laptop lid closing will cause power halt | ≥ 6.15.4 kernel fixed |
| ThinkBook 14 G7+ IAH | 2025-02-18 | Yes | Yes | Yes | Yes | Yes | Yes | – |  |
| ThinkBook 16 G7 ARP | 2025-10-30 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint and \*IR Camera Work | IR Camera needs [linux-enable-ir-emitter](https://github.com/EmixamPP/linux-enable-ir-emitter) |

### XiaoXin series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| XiaoXin 14Air 2020 | 2021-02-16 | Yes | Yes | – | Yes | Yes | Yes |  |  |

### Yoga series

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| ThinkPad Yoga 14 | 2020-09-14 | Yes | Yes | – | Yes | Yes | Yes | Partial: Tablet | [Hardware maintenance available](https://download.lenovo.com/pccbbs/mobiles_pdf/p40_yoga14_mt20fy_yoga460_hmm_en_sp40j47499_01.pdf). |
| [ThinkPad Yoga 260](../../Lenovo_ThinkPad_Yoga_260.md) | 2024-02-25 | Yes | Yes | – | Yes | Yes | Yes |  | Fingerprint reader, TrackPoint, and power management require tweaks to work. |
| [ThinkPad Yoga 370](../../Lenovo_ThinkPad_Yoga_370.md) | 2021-04-25 | Yes | Yes | – | Yes | Yes | Yes | Untested: WWAN, smart card reader |  |
| [ThinkBook 14s Yoga ITL](../../Lenovo_ThinkBook_14s_Yoga_ITL.md) | 2023-10-21 | Yes | Yes | – | Yes | Yes | Yes | Fingerprint Reader: not all models work |  |
| Yoga 530 | 2019-09-29 | Yes | Yes | – | Yes | Untested | Untested | SD card (Untested), Fingerprint Reader (Untested), Tablet (Partial) | Touchpad needs `i8042.noloop i8042.nomux i8042.nopnp i8042.reset` and [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics). |
| Yoga 710 | 2019-10-05 | Yes | Yes | – | Yes | Untested | Yes |  |  |
| Yoga 720 | 2022-01-06 | Yes | Yes | – | Yes | Yes | Yes | No: Fingerprint Reader |  |
| [Yoga 730](../../Lenovo_Yoga_730.md) | 2023-09-01 | Yes | Yes | – | Yes | Yes | Yes | Experimental: Fingerprint Reader\* | \*See [libfprint-vfs009x-git](https://aur.archlinux.org/packages/libfprint-vfs009x-git/) (AUR) |
| Yoga S740-15IRH | 2022-01-16 | Yes | Yes | – | Yes | Yes | Yes | Fingerprint Reader (Untested), SD card (No) |  |
| [Yoga 9 14ITL5](../../Lenovo_Yoga_9_14ITL5.md) | 2023-09-22 | Yes | Yes | – | Yes | Yes | Yes | No: Fingerprint Reader |  |
| Yoga 920 | 2020-09-12 | Yes | Yes | – | Yes | Yes | Yes | No: Fingerprint Reader |  |
| Yoga C930 | 2020-01-17 | Yes | Yes\* | – | Yes | Untested | Yes |  | \*See <https://github.com/droserasprout/lenovo-yoga-c930-linux> for more information and fixes. |
| [Yoga Slim 7 (AMD)](../../Lenovo_Yoga_Slim_7_(AMD).md) | 2026-09-13 | Yes | Yes | – | Yes | Yes | Suspend does not work | Untested: Fingerprint Reader | See <https://github.com/jrandiny/yoga-slim7-ubuntu> for more information and fixes. |
| Yoga Slim 7 Pro (14sARH 2021) | 2022-01-20 | Yes | Yes | – | Yes | Yes | Yes\* |  | \*BIOS version G7CN16WW or above needed for S3 sleep to work. |
| Yoga Slim 7i Pro (Intel Core i7) | 2021-10-01 | Yes\* | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Untested |  | \*See [Intel graphics#Screen flickering](../../Intel_graphics.md#screen-flickering). Keyboard needs `i8042.direct` and `i8042.dumbkbd`. |
| Yoga Slim 7i Ultra Aura (14IPH11) | 2026-08-09 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Yes | Kernel 7.2.x or higher needed |
| [Yoga Slim 9 14ITL5](../../Lenovo_Yoga_Slim_9_(Intel).md) | 2023-04-29 | Yes | [Partial](../../Lenovo_Yoga_Slim_9_(Intel).md#audio) | – | Yes | Yes | Yes |  | Touchpad requires additional work, keyboard - special kernel parameter, and audio - custom [modprobe](../../Kernel_module.md#using-modprobe) option. |
| Yoga C740 | 2021-01-17 | Yes | [Yes\*](../../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | No: Fingerprint Reader |  |
| [Yoga Duet 7 13IML05](../../Lenovo_Yoga_Duet_7_13IML05.md) | 2022-07-08 | Yes | Yes | – | Yes | Yes | Yes | Untested: SD Card | Detachable keyboard/trackpad will connect via Bluetooth, but no events are received. |
| Yoga 9i 15IMH5 | 2021-09-13 | Yes | Yes | – | Yes | Yes | Yes | No: Fingerprint Reader | Issue with bottom speakers. Touchscreen on [X](../../Xorg.md) handles fingers poorly, OK with stylus, perfect with Wayland. |
| Yoga Slim 7 Carbon 14ACN6 | 2022-03-29 | Yes | Yes\* | – | Yes | Yes | Yes |  | \*Speakers have very low volume |
| [Yoga 7 Gen 7 (14ARB7)](../../Lenovo_Yoga_7_Gen_7_(14ARB7).md) | 2025-03-19 | Yes | Yes | – | Yes | Yes | Yes | Partial: S3 sleep |  |
| [Yoga Slim 7 Pro X (14ARH7)](../../Lenovo_Yoga_Slim_7_Pro_X_(14ARH7).md) | 2023-03-19 | Yes | Yes | – | Yes | Yes | Yes |  | Patched [linux](https://archlinux.org/packages/?name=linux) 6.0 with boot parameters required for suspend & microphone, see dedicated page. |
| [Yoga 11e Gen 6](../../Lenovo_Yoga_11e_Gen_6.md) | 2023-01-22 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [Yoga 7i Gen 8 (16IRL8)](../../Lenovo_Yoga_7i_Gen_8_(16IRL8).md) | 2024-02-17 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| Yoga 7 Gen 7 (14IAL7) | 2024-08-05 | Yes | Yes | – | Yes | Yes | Untested | No: S3 sleep, Untested: SDCard |  |
| [Yoga Slim 7i Aura (15ILL9)](../../Lenovo_Yoga_Slim_7i_Aura_(15ILL9).md) | 2025-07-01 | Yes | Yes | – | Yes | Yes | Partial: Fan |  | Problems known after resuming from suspend. |
| [Yoga 7 2-in-1 14AHP9](../../Lenovo_Yoga_7_2-in-1_14AHP9.md) | 2025-06-25 | Yes | Yes | – | Yes | Yes | Yes | Partial: Fingerprint reader `1c7a:0583` |  |
| [Yoga C940](../../Lenovo_Yoga_C940.md) | 2024-12-14 | Yes | Partial | – | Yes | Yes | Yes | Partial: Fingerprint readers `06cb:00be` `27c6:55b4` | Thermal control requires extra tweaking. |
| [Yoga Pro 7 14AHP9](../../Lenovo_Yoga_Pro_7_14AHP9.md) | 2025-01-21 | Yes | Yes | – | Yes | Yes | Yes |  | A [udev](../../Udev.md) rule is required for headphone audio with [PipeWire](../../PipeWire.md). |
| [Yoga 2 (11")](../../Lenovo_Yoga_2_11.md) | 2021-04-07 | Yes | Yes | – | Yes | Yes | Yes |  | A [systemd](../../Systemd.md) unit is required to prevent reboot after shutdown. |
| [Yoga Pro 7 14ASP10](../../Lenovo_Yoga_Pro_7_14ASP10.md) | 2025-06-09 | Yes | Partial | – | Yes | Yes | Yes |  |  |
| [Yoga Pro 7 14ASP9](../../Lenovo_Yoga_Pro_7_14ASP9.md) | 2025-05-15 | Yes | Partial | – | Yes | Yes | Yes |  |  |
| Yoga Pro 7 14IAH10 | 2025-10-02 | Yes | Yes | – | Yes | Yes | Yes | Issues with Wifi 7 Intel BE200 card (commonly reported on other forums) when resuming from suspend. The device disappears and a reboot is needed to fix it. This can be resolved by disabling D3cold<br>`echo 0 > /sys/bus/pci/devices/0000:01:00.0/d3cold_allowed`<br>This can be made persistent across reboots [with a systemd service](https://bbs.archlinux.org/viewtopic.php?pid=2176149#p2176149). |  |
