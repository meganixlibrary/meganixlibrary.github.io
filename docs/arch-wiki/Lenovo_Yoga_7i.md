---
title: "Lenovo Yoga 7i"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_7i"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831196
updated: "2025-04-05"
---

# Lenovo Yoga 7i

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:9a49` | Yes |
| GPU | `8086:46a6` | Yes |
| Wi-Fi | `8086:a0f0` | Yes |
| Wi-Fi | `8086:51f0` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Bluetooth | `8087:0033` | Yes |
| Audio | `8086:a0c8` | Yes |
| Audio | `8086:51c8` | Yes |
| Webcam | `5986:212a` | Yes |
| Webcam | `5986:2146` | Yes |
| Keyboard |  | Yes |
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| Active pen |  | Yes |
| Fingerprint reader | `27c6:55b4` | Yes |

This page provides information for the Gen 6 and Gen 7 version of the Intel-equipped Yoga 7 laptops.

Many of these points mentioned here should also be applicable to Gen 8 versions. See [Lenovo Yoga 7i Gen 8 (16IRL8)](Lenovo_Yoga_7i_Gen_8_(16IRL8).md) for details on one specific Yoga 7i Gen 8 model.

## Installation

If you see `Possibly missing firmware for module xhci_pci` when you run [mkinitcpio](Mkinitcpio.md), you can safely ignore the message as this laptop does not have a Renesas USB3 controller. See [Mkinitcpio#Possibly missing firmware for module XXXX](Mkinitcpio.md#possibly-missing-firmware-for-module-xxxx) for details.

## Accessibility

The speakers do not work out of the box (see [below](Lenovo_Yoga_7i.md#speaker-audio)), so in particular [speech-aided installation](https://wiki.archlinux.org/title/Install_Arch_Linux_with_accessibility_options) is not possible.

## Power management

### Control Power Saving Modes

[Install](Help/Reading.md#installation-of-packages) [power-profiles-daemon](https://archlinux.org/packages/?name=power-profiles-daemon) and then [enable/start](Help/Reading.md#control-of-systemd-units) `power-profiles-daemon.service`.

Desktop environments will then detect support for it.

### Activating S3 sleep

In order to support "Windows Modern Standby", the BIOS does not advertise S3 sleep (suspend to RAM), as discussed in detail [in this forum post](https://bbs.archlinux.org/viewtopic.php?id=234913).

Follow [DSDT#Recompiling it yourself](DSDT.md#recompiling-it-yourself) to patch the DSDT table with the following patch:

```
--- dsdt.dsl
+++ dsdt.dsl
@@ -18,7 +18,7 @@
  *     Compiler ID      "INTL"
  *     Compiler Version 0x20210105 (539033861)
  */
-DefinitionBlock ("", "DSDT", 2, "LENOVO", "CB-01   ", 0x00000002)
+DefinitionBlock ("", "DSDT", 2, "LENOVO", "CB-01   ", 0x00000003)
 {
     External (_GPE.AL6F, MethodObj)    // 0 Arguments
     External (_GPE.P0L6, MethodObj)    // 0 Arguments
@@ -516,7 +516,7 @@

     Name (SS1, Zero)
     Name (SS2, Zero)
-    Name (SS3, Zero)
+    Name (SS3, One)
     Name (SS4, One)
     OperationRegion (GNVS, SystemMemory, 0x45AB8018, 0x0A9B)
     Field (GNVS, AnyAcc, Lock, Preserve)
```

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method) for more details on the general context.

### Battery conservation mode

See [Laptop/Lenovo#Battery conservation mode](Laptop/Lenovo/lenovo.md#battery-conservation-mode).

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | No | Yes | Enables Fn lock |
| `F1` | Yes | Yes | `XF86AudioMute` |
| `F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `F4` | Yes | Yes | `XF86AudioMicMute` |
| `F5` | Yes | Yes | `XF86MonBrightnessDown`, see [below](Lenovo_Yoga_7i.md#brightness-keys) |
| `F6` | Yes | Yes | `XF86MonBrightnessUp`, see [below](Lenovo_Yoga_7i.md#brightness-keys) |
| `F7` | Yes | Yes | `Super+p` |
| `F8` | Yes³ | Yes | `XF86RFKill`, toggles soft-block Wi-Fi and bluetooth |
| `F9` | Yes | Yes | `Super+i` |
| `F10` | Yes | Yes | `Super+l` |
| `F11` | Yes | Yes | `Ctrl+Alt+Tab` |
| `F12` | Yes | Yes | `XF86Calculator` |
| `Ins` | No | Yes | Opens Lenovo Vantage on Windows, not usable on Linux |
| `Print` | Yes | Yes | `Mod+Shift+s` |
| `Fn+Space` | No | Yes | Change keyboard backlight level |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
3. systemd-logind handles this by default

### Brightness keys

The brightness hotkeys only emit signals after resuming from suspend-to-RAM or hibernation, but not after (re)booting. This is because they depend on initialization by an ACPI method which is called when resuming from a sleep state but not on boot.

This should be fixed in kernel 6.2.x: <https://bugzilla.kernel.org/show_bug.cgi?id=214899>

## Speaker audio

[Install](Help/Reading.md#installation-of-packages) all the packages listed by [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware).

If your speakers sound tinny due to ALSA only using the tweeters, use the `snd-sof-intel-hda-common hda_model=alc287-yoga9-bass-spk-pin` [kernel module parameter](Kernel_module.md#setting-module-options).

On more recent kernels (>=6.11.0 at least), use `snd-sof-intel-hda-generic hda_model=alc287-yoga9-bass-spk-pin` instead.

## Tablet PC

[Install](Help/Reading.md#installation-of-packages) [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) to get the accelerometer working and enable support for screen rotation in Destop Environments such as [GNOME](GNOME.md) or [KDE](KDE.md).

Check out [Tablet PC](Tablet_PC.md) for more information.

### GNOME Screen Rotation

See [Tablet PC#With GNOME 2](Tablet_PC.md#with-gnome-1).

## Fingerprint reader

There is experimental support for the Goodix 55b4 fingerprint reader this laptop ships with. Thanks to the [Goodix Fingerprint Discord](https://discord.com/invite/6xZ6k34Vqg).

> **Note:** If you are dual-booting, Windows will reflash the reader every time you boot Windows and then it will not work in Linux until you flash it again (but this does not clear enrolled fingerprints). So it's best to pick one OS to use the fingerprint reader in. You can disable the reader in Device Manager in Windows to prevent reflashing.

To get it working:

1. Install [fprintd](https://archlinux.org/packages/?name=fprintd) and [libfprint-goodixtls-55x4](https://aur.archlinux.org/packages/libfprint-goodixtls-55x4/) (AUR)
2. Follow the instructions at <https://github.com/goodix-fp-linux-dev/goodix-fp-dump#how-to-use-it> to reflash the firmware of the fingerprint reader
3. [Start](Help/Reading.md#control-of-systemd-units) the [fprintd](https://archlinux.org/packages/?name=fprintd) service for the first time and enroll fingerprints in your DE or following instructions in [fprint](Fprint.md)

There is a known issue with this experimental driver where sometimes after a long sleep mode period you will need to [restart](Help/Reading.md#control-of-systemd-units) the [fprintd](Fprint.md) service to get it working again.

## Screen flickering

If you see screen flickering or stuttering, follow the instructions at [Intel graphics#Screen flickering](Intel_graphics.md#screen-flickering).
