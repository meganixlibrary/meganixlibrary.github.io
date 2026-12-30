---
title: "Laptop/Dell"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Dell"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 888152
updated: "2026-10-18"
---

# Laptop/Dell

[Acer](Acer.md) – [Apple](Apple.md) – [ASUS](ASUS.md) – Dell – [Framework](Framework.md) – [HP](HP.md) – [IBM/Lenovo](Lenovo.md) – [MSI](MSI.md) – [Samsung](Samsung.md) – [Sony](Sony.md) – [Toshiba](Toshiba.md) – [Other](Other.md)

## Software

[Dell](https://en.wikipedia.org/wiki/Dell) offers in-house Linux support for a subset of hardware, contributing to the `dell-smm-hwmon` [kernel module](../Kernel_module.md) (refer to it's documentation here[\[1\]](https://docs.kernel.org/hwmon/dell-smm-hwmon.html)) and providing native Linux utilities to control hardware on supported devices. These utilities include:

- [libsmbios](https://archlinux.org/packages/?name=libsmbios) a suite of programs for controlling hardware. Key programs include:
  - `smbios-battery-ctl`: Get and set battery charge configuration
  - `smbios-keyboard-ctl`: Control keyboard backlight illumination and light sensors
  - `smbios-lcd-brightness`: Set separate screen brightness for battery and mains
  - `smbios-sys-info`: Get and set service, asset and property tags
  - `smbios-thermal-ctl`: Get and set thermal modes - usually balanced, cool-bottom, quiet, and performance
  - `smbios-wireless-ctl`: Get and control the status of radio hardware
- [dell-command-configure](https://aur.archlinux.org/packages/dell-command-configure/) (AUR) (`cctk`) enables BIOS configuration from userland. On some devices this is the only method for configuring and persisting custom battery charge behaviour.

ACPI `platform_profiles` are natively supported on newer kernels which enables setting thermal modes without Dell specific software.[\[2\]](https://web.git.kernel.org/pub/scm/linux/kernel/git/pdx86/platform-drivers-x86.git/commit/?h=for-next&id=996ad412981024a9bb90991ab195685d37187bbd)

Dell also makes firmware updates for some devices available via the [Linux Vendor firmware Service (LVFS)](../Fwupd.md).

## Accessibility

- The firmware is graphical and has a tightly-packed simple text menu (with expandable categories) on the left, with fairly small text.
- All the settable options are in a large pane on the right, again.
- *Apply* must be clicked to make any changes.
- The touch screen and the touchpad work in the firmware, and the tabulation and arrow keys also allow cursoring around the different options and buttons.
  - The `Tab` key alternates between three zones: the menu at the left, the settings pane at the right, and the *Apply*, *Restore Settings*, and *Exit* buttons. The arrow keys must then be used to cursor around the items within each of those zones.
- The firmware contains many radio buttons and checkboxes, but these are only in the right pane.

## Model list

### Alienware

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Alienware M11x | 2012-02-28 | Yes | Yes | Yes | Yes | – | Untested |  |  |
| Alienware M14xR2 | 2013-06-15 | Yes | Yes | Yes | Yes | Untested | Untested |  |  |

### Inspiron

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Inspiron 13 2-in-1 (5368) | 2016-12-20 | Yes | Yes | – | Yes | Yes | Untested |  |  |
| [Inspiron 13 2-in-1 (5378)](../Dell_Inspiron_13_(5378).md) | 2023-10-14 | Yes | Yes | – | Yes | Yes | Untested |  |  |
| Inspiron 13 (5391) | 2021-03-30 | Yes | Yes\* | – | Yes | Untested | Untested | Untested:<br>Fingerprint reader | \*Needs `snd_hda_intel.dmic_detect=0` |
| Inspiron 13 (7348) | 2021-05-28 | Yes | Yes | – | Yes | Yes | Hibernate: Untested |  |  |
| Inspiron 13 (7370) | 2017-12 | Yes | Yes | – | Yes | Yes | Partial\* | [Fingerprint reader is unsupported](https://bugs.launchpad.net/ubuntu/+source/libfprint/+bug/1641290). | \*Does not wake up after closing the screen lid.<br>`Fn` [Wireless toggle does not work](https://bugzilla.kernel.org/show_bug.cgi?id=198393) |
| Inspiron 14 (3420) | 2016-09-03 | Yes | Yes | Yes | Yes | Untested | Hibernate: Untested |  | Requires [broadcom-wl-dkms](https://archlinux.org/packages/?name=broadcom-wl-dkms) |
| Inspiron 14 (5425) | 2023-01-18 | Yes | Yes | Yes | Yes | Yes | Yes | SD card reader: Untested |  |
| Inspiron 14 2-in-1 (7425) | 2022-01-24 | Yes | Yes | Yes | Yes | Yes\* | Yes |  | \*Fingerprint reader and Bluetooth cause system to hang on wake from sleep, need to add scripts to shutdown on sleep and restart on wake. |
| Inspiron 14 Plus (7430) | 2023-03 | Yes | Yes | – | Yes | Yes | Yes\*<br>Hibernate:Untested | Fingerprint reader: Untested | HDMI always turn on NVIDIA, but monitor through thunderbolt can work with Intel only. Sound works better with pipewire. |
| Inspiron 14 (7490) | 2023-08-28 | HDMI untested | Yes | – | Yes | Yes | Yes\*<br>Hibernate:Untested | SD card reader: Untested | Requires AHCI to be [manually enabled](https://github.com/foremind/Dell-Inspiron-7490-OpenCore/tree/main/Fix-BIOS-Settings) |
| Inspiron 15 (3511) | 2026-10-18 | Untested: Dedicated GPU, HDMI, DisplayPort | Yes | – | Yes | Untested | Yes | Untested: Thunderbolt | S3 sleep requires a DSDT patch |
| Inspiron 15 (3521) | 2025-07-06 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Inspiron 15 (3525) | 2023-08-08 | HDMI untested | Yes | – | Yes | Yes | Yes\*<br>Hibernate:Untested |  | \*[Disabling C6 states](https://github.com/jfredrickson/disable-c6) fixes closing the lid and suspending |
| [Inspiron 15 (3593)](../Dell_Inspiron_3593.md) | 2024-11-09 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Inspiron 15 (5515) | 2021-07-01 | Yes | Yes | Yes | Yes | Partial\* | Yes |  | \* Not reliable, needs restarting or running `modprobe -r btusb && modprobe btusb` as root when having issues. |
| Inspiron 15R (5521) | 2022-09-26 | HDMI untested | Yes | Yes | Yes | Yes | Untested | SD card reader: Untested | Function keys need to be manually assigned. |
| Inspiron 15 (5547) | 2016-01-25 | AMD GPU: Untested | Yes | Yes | Yes | Yes | Untested | SD card reader: Untested |  |
| Inspiron 15 (5559) | 2021-07-19 | Yes | Yes | Yes | Yes | Untested | Untested |  |  |
| Inspiron 15 (5566) | 2020-09-24 | HDMI untested | Yes | Untested | Yes | Yes | Untested | SD card reader: Untested |  |
| Inspiron 15 (5567) | 2020-04-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [Inspiron 15 (5575)](../Dell_Inspiron_5575.md) | 2019-12-01 | Yes | Yes | Yes | Yes | Yes | Yes | Untested:<br>HDMI<br>SD card reader |  |
| Inspiron 15 (7537) | 2016-06-01 | Yes | Yes | Yes | Yes | Yes | Yes | Volume up / down button needs some modifying to work all other buttons work with drivers that come with the kernel. ACPI battery is not detected on bootup and requires you to plug in and out the AC adapter. |  |
| Inspiron 15 (7548) | 2015-05 | HDMI untested | Untested | – | Yes | Yes | Hibernate: Untested | SD card reader: Untested | If the kernel [panics](https://bbs.archlinux.org/viewtopic.php?id=200763) during bootup replace the 'keyboard'-hook with the specific module. |
| Inspiron 15 (7559) | 2016-08 | Yes\* | Yes | Yes | Yes | Yes | Yes |  | \*[bumblebee with issue](https://github.com/Bumblebee-Project/bbswitch/issues/140) |
| Inspiron 15 (7566) | 2025-03 | Yes | Yes\* | Yes | Yes | Yes | Yes |  | \*Subwoofer requires channel remapping via HDAJackRetask. |
| Inspiron 15 (7570) | 2021-10-27 | Yes | Yes | Yes | Yes | Yes | Yes | USB-C DisplayPort alt-mode tested with a Dell P2721Q monitor. 65W of power, USB hub and Video delivered over USB-C work well. Rare issues with the monitor sometimes losing the video connection when switching users or logging out (on resolution changes). The power and USB keep working though. |  |
| [Inspiron 15 (7586)](../Dell_Inspiron_7586.md) | 2019-07-01 | Yes | Yes | – | Yes | Yes | Hibernate: Untested | Webcam: Untested | Fingerprint reader works with proprietary driver. |
| [Inspiron 15 (7590)](../Dell_Inspiron_15_(7590).md) | 2020-02 | Yes | Partial\* | – | Yes | Untested | Yes | Thunderbolt: Untested | \*See dedicated page |
| Inspiron 16 (5620) | 2024-03-15 | Yes | Yes | – | Yes | Yes | Yes | Fingerprint Reader: Working SD card: Not tested |  |
| [Inspiron 16 Plus (7620)](../Dell_Inspiron_16_Plus_(7620).md) | 2022-08-08 | Yes | Only bottom speakers work | – | Yes | Yes | Yes | Finger print reader: It works if it is used only in one operating system |  |
| [Inspiron 16 2-in-1 (7620)](../Dell_Inspiron_16_2-in-1_(7620).md) | 2022-12-12 | Yes | Only bottom speakers work | – | Yes | Yes | Yes |  |  |
| Inspiron 15 (5590) | 2026-02-25 | Yes | Yes | – | Yes | Yes | Yes |  |  |

### Latitude

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Latitude D620 | 2007-05-17 | Yes | Yes | Yes | Yes | – | Yes | Untested: Smart card reader |  |
| Latitude D630 | 2015-12-01 | Yes | Yes | Yes | Yes | – | Untested |  |  |
| Latitude D820 | 2007-05-17 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Latitude D830 | 2007-08-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Latitude 3540 | 2022-06-28 | Yes | Yes | Yes | Yes | Yes | Yes | Flaky Bluetooth coexistence with Wi-Fi |  |
| Latitude E5400 | 2021-11-11 | Yes | Yes | Yes | Yes | Untested | Yes | Bluetooth LED does not glow. |  |
| Latitude 5290 2-in-1 | 2022-05 | Yes | Yes | – | Yes | Yes | Power off: OK | Untested:<br>Webcam<br>Fingerprint sensor |  |
| Latitude 5490 | 2022-02 | Yes | Yes\* | Yes | Yes | Yes | Hibernate: Untested\*\* | Random Screen flicker with *i915 \[drm\] \*ERROR\* CPU pipe A FIFO underrun* in kernel logs. Solved with `intel_idle.max_cstate=4` | \*[audio mute LED](../Laptop.md#audio-mute-led) use `model=mute-led-gpio`<br>\*\*[Kernel panic on suspend](https://bbs.archlinux.org/viewtopic.php?pid=1902231#p1902231) solved with `acpi_enforce_resources=lax i915.enable_dc=0` |
| Latitude E5500 | 2016-03-01 | Yes | Yes | Untested | Yes | Untested | Yes |  |  |
| Latitude E5520 | 2024-01-15 | Yes | Yes | Untested | Yes | Yes | Untested |  | Buggy SD card reader<br>CPU would sometimes get stuck at minimum frequency, fixed with [Lenovo ThinkPad T480#CPU stuck at minimum frequency](../Lenovo_ThinkPad_T480.md#cpu-stuck-at-minimum-frequency) |
| [Latitude E5430](../Dell_Latitude_E5430.md) | 2016-02-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Latitude E5540 | 2016-02-01 | Yes | Yes | Yes | Yes | Untested | Untested |  |  |
| Latitude E5570 | 2017-02-01 | Yes | Yes | Yes | Yes | Untested | Untested |  | BIOS may report incorrect RAM size, OK on UEFI. |
| Latitude E5580 | 2018-07-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Latitude E5401 | 2019-10 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested | Untested:<br>Webcam<br>Thunderbolt | Poor thermal design (i7 i7-9850H CPU @ 2.60GHz) |
| Latitude E5270 | 2023-10-11 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader |  |
| Latitude E6220 | 2016-02-01 | Yes | Yes | Yes | Yes | Untested | Yes | Fingerprint reader |  |
| Latitude E6230 | 2018-12 | Yes | Yes | Yes | Yes | – | Hibernate: Untested | RFID reader requires [enabling RFID radio](https://blog.g3rt.nl/enable-dell-nfc-contactless-reader.html)<br>Touchpad (alps a10) shaky |  |
| Latitude E6410 | 2018-06-01 | Yes | Yes | Yes | Yes | No | Partial\* | Fingerprint Sensor not functioning, no drivers seem to exist | \*Suspension on closing the lid not working right |
| Latitude E6410 (BIOS A16) | 2018-08-01 | Yes | Yes | Yes | Yes | Untested | Untested | SD card reader is unreliable. For advanced touchpad functionality see [Touchpad Synaptics](../Touchpad_Synaptics.md) |  |
| Latitude E6420 | 2011-08-19 | Yes | Yes | Yes | Yes | Untested | Yes | Fingerprint reader<br>NFC (BCM5880) |  |
| Latitude E6430 | 2018-12 | Yes | Yes | Yes | Yes | Untested | Hibernate: Untested | Touchpad shaky, use [pcsc-tools](https://archlinux.org/packages/?name=pcsc-tools) for smartcards and [enable](https://blog.g3rt.nl/enable-dell-nfc-contactless-reader.html) NFC/RFID if needed. |  |
| Latitude E6530 | 2014-10-01 | Yes\* | Yes | Yes | Yes | Yes | Yes |  | \*If Optimus is enabled, output is VGA only, otherwise HDMI works when NVIDIA GPU is disabled in BIOS. |
| [Latitude E7270](../Dell_Latitude_E7270.md) | 2017-01-01 | Yes | Yes | Yes | Yes | Untested | Yes\* |  | \*After UEFI update<br>High suspend usage with power share port active |
| [Latitude 7370](../Dell_Latitude_7370.md) | 2026-05-05 | Yes | Yes | – | Yes | Yes | Untested |  |  |
| Latitude 7390 ( 2-in-1 ) | 2019-02-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [Latitude E7440](../Dell_Latitude_E7440.md) | 2019-05-11 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [Latitude E7450](https://www.dell.com/us/business/p/latitude-e7450-ultrabook/pd?oc=cal147w7pf2) | 2026-06-30 | Yes | Yes | Yes | Yes | Untested | Yes | Modem: No<br>Synaptics touchpad + stick. |  |
| Latitude E7470 | 2021-01-25 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [Latitude 3500](../Dell_Latitude_3500.md) | 2020-10-28 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader works with proprietary driver. | See linked article for more details |
| Latitude 5580 | 2017-11-06 | Yes | Yes | Yes | Yes | Yes | Yes\* |  | \*Needs BIOS update (with [fwupd](../Fwupd.md)) to avoid occasional black screen when resuming |
| Latitude 5420 | 2023-04-20 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader works with proprietary [libfprint-2-tod1-broadcom](https://aur.archlinux.org/packages/libfprint-2-tod1-broadcom/) (AUR) |  |
| Latitude 5520 | 2024-03-24 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader works with proprietary [libfprint-2-tod1-broadcom](https://aur.archlinux.org/packages/libfprint-2-tod1-broadcom/) (AUR) |  |
| Latitude 7280 | 2024-05-07 | Yes | Yes | Yes | Yes | Yes | Yes | No: Fingerprint reader<br>NFC reader |  |
| Latitude 7420 | 2020-10 | Yes | Yes | – | Yes | Yes | Yes\* |  | \*See: <https://github.com/intel/thermal_daemon/issues/341> |
| Latitude 7430 | 2026-01-30 | Untested: HDMI, DisplayPort | Yes | – | Yes | Yes | Yes | Yes: Fingerprint reader (with proprietary driver [libfprint-2-tod1-broadcom](https://aur.archlinux.org/packages/libfprint-2-tod1-broadcom/) (AUR))<br>Untested: SIM card reader, Thunderbolt | S3 sleep is not supported<br>When resuming from hibernation, system freezes a lot unless swap is disabled after resumption |
| Latitude 7480 | 2019-11-07 | Yes | Yes | Yes | Yes | Yes | Untested | No: IR Webcam<br>Fingerprint reader |  |
| [Latitude 7490](../Dell_Latitude_7490.md) | 2019-05-11 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Latitude 5511 | 2020-10 | Yes | Yes | Untested | Yes | Untested | Untested | Fix freezes with `nvme_core.default_ps_max_latency_us=0` |  |
| [Latitude 3420](../Dell_Latitude_3420.md) | 2022-02-04 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Untested | Untested |  |  |
| Latitude 7450 | 2025-07-08 | Yes | Yes | – | Yes | Untested | Yes | Webcam does not work. Shows up as multiple inpu6 devices | Fingerprint reader requires [libfprint-2-tod1-broadcom-cv3plus](https://aur.archlinux.org/packages/libfprint-2-tod1-broadcom-cv3plus/) (AUR). |
| Latitude 3310 | 2024-11-05 | Yes | Yes | Yes\* | Yes | Yes | Yes | `modprobe r8169` needs to be run for functionality within the Ethernet port (Ethernet through USB works automatically) |  |

### Precision

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Precision M4800 | 2024-08-23 | Yes\* | Yes | Yes | Yes | Yes\*\* | Yes\*\*\* | \*`nomodeset` *may* be required to boot.<br>\*\*[broadcom-bt-firmware-git](https://aur.archlinux.org/packages/broadcom-bt-firmware-git/) (AUR) needed.<br>\*\*\*[power-profiles-daemon](../CPU_frequency_scaling.md#power-profiles-daemon) required |  |
| Precision M6700 | 2017-01-01 | Yes | HDMI audio: Untested | Yes | Yes | Untested | Yes | Occasional GPU freezes with "GPU has fallen off the bus" errors since kernel 4.14.15-1 and NVIDIA 387.34 |  |
| Precision 7710 | 2017-11-01 | Yes | HDMI audio: Untested | Yes | Yes | Untested | Yes | Suspend works without hard drive password.<br>`xcalib -a -i` is very slow.<br>kernel≥5.12.9 or nvidia≥465.24.02-5 causes no display to be seen after X launches. DFP-2 shows as disconnected. |  |
| Precision 7760 | 2024-05-06 | Yes | HDMI audio: Untested | Yes | Yes | Yes | Yes | S3 Sleep is disabled in ACPI, can be re-enabled by injecting modified ACPI [DSDT](../DSDT.md) via acpi_override. Edit the dsdt.dsl file to remove the if statement for S3 state. However many ACPI errors result from this. |  |
| Precision 7780 | 2024-09-12 | Yes | HDMI audio: Untested | Yes | Yes | Yes | Hibernation: Untested | S3 Sleep is disabled in ACPI; modified ACPI [DSDT](../DSDT.md) untested. |  |
| Precision 5510 | 2020-04-01 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested | Essentially the same device as the [Dell XPS 15 (9550)](../Dell_XPS_15_(9550).md) |  |
| Precision 3530 | 2020-07-01 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested | You need to disable early microcode loading. Upgrade Thunderbolt controller to latest firmware from Windows and optionally disable Thunderbolt security within the BIOS (e.g. for TB16 docking station). |  |
| Precision 3531 | 2017-08-27 | Yes | Yes | Yes | Yes | – | Untested |  | Needs `snd-hda-intel.model=laptop` |
| Precision 5520 | 2018-02-01 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested | Essentially the same device as the [Dell XPS 15 (9560)](../Dell_XPS_15_(9560).md) |  |
| Precision 5530 | 2023-02-21 | Yes | Yes | Yes | Yes | Yes\* | Yes | \*Needs occasional driver reloads with `modprobe btusb`. Need to change sleep state as per [Dell XPS 15 (9570)](../Dell_XPS_15_(9570).md). |  |
| [Precision 5570](../Dell_Precision_5570.md) | 2022-05-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Precision 5760 | 2023-12-24 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  |  |

### Pro

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Pro 14 Plus (PB14250) | 2026-03-11 | Yes | Yes | Yes if installed | Yes | Yes | Yes | Yes: Webcam\* | \- Fingerprint needs libfprint-tod (see [fprint page](../Fprint.md#installation))<br>\- \*The webcam works. tested 260610. |

### Studio

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Studio 1749 | 2013-01-04 | Yes | Yes\* | Yes | Yes | – | Hibernate: Untested |  | \*Add `options snd-hda-intel index=0 model=dell-m6-dmic` to `/etc/modprobe.d/alsa-base.conf` |
| Studio XPS M1640 | 2009-08 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Studio 1555 | 2013-04-30 | Yes | Yes | Yes | Yes | Untested | Yes |  |  |

### Vostro

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Vostro 1310 | 2009-06-24 | Yes | Yes | Yes | Yes | Unknow | Yes |  |  |
| Vostro 1320 | 2009-12-04 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader: Untested, should work like [Dell XPS M1330#Fingerprint reader](../Dell_XPS_M1330/M1530.md#fingerprint-reader) |  |
| Vostro 1000 | 2011-03-28 | Yes | Yes | Yes | Yes | – | Yes |  | Add `hpet=disable` if resume does not work after suspend |
| Vostro 5481 | 2019-11-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Vostro 3360 | 2017-11-21 | Yes | Yes | Yes | Yes | Untested | Yes |  |  |
| Vostro 3583 | 2019-12-21 | Yes | Yes | Yes | Yes | Yes | Yes |  | Reload `ath10k_pci` after resuming from sleep if Wi-Fi stops working |
| Vostro 3530 | 2023-01-01 | Yes | Yes | Yes | Yes | Untested | Yes |  |  |
| Vostro 3560 | 2020-02-01 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Vostro 3591 | 2026-10-6 | Yes | Yes | Yes | Yes | Yes | Untested |  |  |
| Vostro 5590 | 2021-01-23 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Untested |  |  |
| Vostro 7500 | 2020-10-16 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | – | Untested | No: Finger print scanner |  |
| Vostro 7620 | 2022-09-05 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Untested | Yes | Untested | Untested | Fingerprint reader requires [libfprint](https://archlinux.org/packages/?name=libfprint) |  |

### XPS

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| XPS L322 | 2013-03 | Yes | Yes | – | Yes | Untested | Yes | ALPS Touchpad recognized only as PS/2 mouse, two-finger scroll, finger tap-to-click, etc... does not work. |  |
| [XPS M1330](../Dell_XPS_M1330/M1530.md) | 2021-01 | Yes | Yes | Yes | Yes | Yes | Yes\* |  | \**acpi_cpufreq* see: [forums](https://bbs.archlinux.org/viewtopic.php?id=44500) |
| [XPS 13 (9333)](../Dell_XPS_13_(9333).md) | 2016-16-16 | Yes | Yes | – | Untested | Untested | Untested |  |  |
| [XPS 13 (9310)](../Dell_XPS_13_(9310).md) | 2016-16-16 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [XPS 13 (9315)](../Dell_XPS_13_(9315).md) | 2022-11-26 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Yes | Webcam: no |  |
| [XPS 13 (9343)](../Dell_XPS_13_(9343).md) | 2016-16-16 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [XPS 13 (9350)](../Dell_XPS_13_(9350).md) | 2016-11-16 | Yes | Yes | – | Yes | Yes | Yes |  | Apply firmware updates |
| [XPS 13 (9360)](../Dell_XPS_13_(9360).md) | 2016-11-16 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [XPS 13 (9370)](../Dell_XPS_13_(9370).md) | 2018-05-29 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [XPS 13 (9380)](../Dell_XPS_13_(9380).md) | 2020-06-19 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [XPS 13 2-in-1 (9365)](../Dell_XPS_13_2-in-1_(9365).md) | 2017-10-22 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [XPS 13 (7390)](../Dell_XPS_13_(7390).md) | 2019-12-21 | Yes | Yes | – | Yes | Yes | Yes | Untested: Fingerprint sensor |  |
| [XPS 13 (9350) 2024](../Dell_XPS_13_(9350)_2024.md) | 2025-06-10 | Yes | Yes | – | Yes | Yes | Yes | IR camera not work | Apply firmware updates |
| [XPS 13 2-in-1 (7390)](../Dell_XPS_13_2-in-1_(7390).md) | 2019-09-01 | Yes | Yes | – | Yes | Yes | Yes | No: Camera, Fingerprint Sensor | System freezes on boot. See device page for fix. |
| [XPS 15](../Dell_XPS_15.md) | 2016-11-17 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [XPS 17 (9700)](../Dell_XPS_17_(9700).md) | 2020-09-18 | Yes | Yes | – | Yes | Yes | Yes |  |  |
| [XPS 17 (9710)](../Dell_XPS_17_(9710).md) | 2023-04-23 | Yes | Yes | – | Yes | Yes | Yes |  | Touchpad input may sometimes feel slow, potential fix is to update the touchpad driver in Windows. See [Dell XPS 17 (9710)#Touchpad](../Dell_XPS_17_(9710).md#touchpad) |
| XPS 13 2-in-1 (9310) | 2021-03-24 | Yes | Yes | – | Yes | Yes | Yes | Fingerprint reader `27c6:532d` unsupported, other model needs [libfprint-tod-git](https://aur.archlinux.org/packages/libfprint-tod-git/) (AUR) or [libfprint-2-tod1-xps9300-bin](https://aur.archlinux.org/packages/libfprint-2-tod1-xps9300-bin/) (AUR) |  |

### G3

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| G3 15 3590 | 2020-19-10 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes | [CUDA](../General-purpose_computing_on_graphics_processing_units.md#cuda) is not working with Linux 5.9 | Works well with [optimus-manager-git](https://aur.archlinux.org/packages/optimus-manager-git/) (AUR), follow their [page on power management](https://github.com/Askannz/optimus-manager/wiki/A-guide--to-power-management-options#configuration-1--built-in-power-management-inside-the-nvidia-driver). |

### G5

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [G5 5590-9340](../Dell_G5_5590-9340.md) | 2020-08-20 | Yes | Yes | Yes | Yes | Yes | Yes | No: Fingerprint reader\* | \*drivers might be extracted from Ubuntu image of this laptop |

### G7

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| G7 7700 | 2022-05-17 | Yes | Yes | Yes | Yes | Yes | Hibernate: Untested | No: Fingerprint reader | No fine backlight control, no RGB control |

### G15

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| G15 5511 | 2025-10-18 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  | [awcc-git](https://aur.archlinux.org/packages/awcc-git/) (AUR) can be used for lights and fans control |
| G15 5515 AMD EDITION | 2022-02-12 | Yes | Yes | Yes | Yes | Yes | Yes |  | Touchpad disables randomly on boot, create<br>`/etc/modprobe.d/i2c-touchpad.conf`<br>```<br>softdep i2c_hid pre: pinctrl_amd<br>``` |
| G15 5520 NVIDIA | 2022-08-30 | Yes | Yes | Yes | Yes | Yes | Hibernation: No |  |  |
| [G15 5525](../Dell_G15_5525.md) | 2023-03-10 | Yes | Yes\* | Yes | Yes | Yes | Yes |  |  |
| [G15 5530](../Dell_G15_5530.md) | 2025-08-09 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Hibernation: Untested |  | [awcc-git](https://aur.archlinux.org/packages/awcc-git/) (AUR) can be used for lights and fans control |

### G16

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| G16 7630 | 2023-01-03 | Yes | Yes | Yes | Yes | Untested | Yes |  | [awcc-git](https://aur.archlinux.org/packages/awcc-git/) (AUR) works fine for fan control and G-Mode. Screen brightness control works through [brightnessctl](https://archlinux.org/packages/?name=brightnessctl) |
