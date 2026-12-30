---
title: "Lenovo Yoga Pro 7 14AHP9"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_Pro_7_14AHP9"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 876979
updated: "2026-05-28"
---

# Lenovo Yoga Pro 7 14AHP9

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU | `1002:1900` | Yes |
| Webcam | `174f:1820` | Yes |
| Bluetooth | `0489:e0d8` | Yes |
| Audio | `1002:1640` | Yes\* |
| Wi-Fi | `14c3:0616` | Yes |
| TPM |  | Yes |

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Accessibility

The UEFI offers one mode of operation, **GUI**.

The GUI can be navigated to some degree via the keyboard. `Left` and `Right` arrow keys to move the selection and `Space` to activate.

> **Note:** Blind users may want to request the help of a sighted person to change UEFI settings

## Firmware

[fwupd](Fwupd.md) does not support this device yet and likely is not going to.

Lenovo support page for this model only provides *.exe* installer for UEFI updates. There is no option in the UEFI itself to select a binary blob from USB stick.

CPPC is enabled in UEFI in the latest BIOS update, otherwise the kernel falls back to the legacy `acpi_cpufreq` driver for [CPU frequency scaling](CPU_frequency_scaling.md). This is resolved in Linux 6.12. [\[1\]](https://lore.kernel.org/linux-acpi/20240910031524.106387-1-superm1@kernel.org/)

Battery charge threshold is supported.

### Updating UEFI

> **Note:** Make sure your device is on AC power

[A workaround](https://www.reddit.com/r/Lenovo/comments/1i7qyr1/psa_how_to_update_bios_on_lenovo_yoga_pro_7_gen_9/) is to install the UEFI from [Windows PE](Windows_PE.md). A common choice is [Hiren's Boot CD](Windows_PE.md#custom-windows-pe-images). Boot into the live environment, download [the update file](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/yoga-series/yoga-pro-7-14ahp9/downloads/driver-list/) and install it.

### Secure boot

> **Warning:** Installing with Microsoft vendor keys is recommended as there are not any reports indicating if it is fully safe yet. No Option ROMs in the below output provides some confidence, however it is up to the user as you risk bricking your device.

The firmware only allows restoring Microsoft vendor keys, and does not have any options to install any custom keys. To install keys you can use tools such as `sbctl`. No Option ROMs appear to be present as per testing with:

```
# cp /sys/kernel/security/tpm0/binary_bios_measurements eventlog
# tpm2_eventlog eventlog | grep "BOOT_SERVICES_DRIVER"
```

See [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) for more details.

## Issues

### Headphones

There is an issue with using headphones through the 3.5mm jack when using [PipeWire](PipeWire.md). When headphones are connected, little to no sound may be audible. To resolve this, adjust the `Bass Speaker` volume to 100% using `amixer` when the headphones are plugged in. After that, the regular volume control in PipeWire will function as expected.

```
amixer -c 1 sset 'Bass Speaker' 100%
```

The `Bass Speaker` volume must be adjusted every time headphones are connected.

> **Note:** The `amixer` command is provided by the [alsa-utils](https://archlinux.org/packages/?name=alsa-utils) package.

### Laptop Built-in Speakers

Another issue with sound on Lenovo Yoga Pro models (specifically on `14IMH9` and `14AHP9` and `14IAP7`) is sound card pin mixup. It manifests as follows: changing volume does not seem to have any effect, but when setting it to 0% volume does actually turn off. To fix volume control you need to create `/etc/modprobe.d/mysound.conf` with row below and reboot:

```
options snd_sof_intel_hda_generic hda_model=alc287-yoga9-bass-spk-pin
```

The quirk is know in linux kernel, e.g. see the constant `ALC287_FIXUP_YOGA9_14IAP7_BASS_SPK_PIN` in [kernel realtek patches](https://github.com/torvalds/linux/blob/master/sound/pci/hda/patch_realtek.c) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-15—HTTP 404\]

Supposedly its been fixed with [kernel patch](https://lore.kernel.org/all/20231207182035.30248-1-tiwai@suse.de/) but I needed the manual modprobe option.

### Panel Self Refresh issues

PSR can cause flickering and random freezes/crashes, see [AMDGPU#Frozen or unresponsive display (flip done timed out)](AMDGPU.md#frozen-or-unresponsive-display-flip_done-timed-out) for details.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | No | Yes | Enables Fn lock |
| `F1` | Yes | Yes | `XF86AudioMute` |
| `F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `F4` | Yes | Yes | `XF86AudioMicMute` |
| `F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `F7` | Yes | Yes | `Super+p` |
| `F8` | Yes | Yes | `XF86RFKill` |
| `F9` | Yes | Yes | `Super+i` |
| `F10` | Yes | Yes | `Super+l` |
| `F11` | Yes | Yes | No symbol |
| `F12` | Yes | Yes | `XF86Calculator` |
| `Fn+Space` | No | Yes | Enables/disables keyboard backlight |
| `Fn+I` | Yes | No | `Insert` |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+S` | Yes | No | `Print` |
| `Fn+K` | Yes | No | `Scroll Lock` |
| `Fn+B` | Yes | No | `Pause` |
| `Fn+M` | Yes | No | `XF86TouchpadToggle` |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Right` | Yes | Yes | `End` |
| `Fn+Up` | Yes | Yes | `Page Up` |
| `Fn+Down` | Yes | Yes | `Page Down` |

1. The key is visible via `xev` and similar tools
2. The physical key has a symbol on it, which describes its function

## See also

- Specifications: <https://psref.lenovo.com/syspool/Sys/PDF/Yoga/Yoga_Pro_7_14AHP9/Yoga_Pro_7_14AHP9_Spec.pdf>
- Documentation: <https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/yoga-series/yoga-pro-7-14ahp9/document-userguide/doc_userguide>
