---
title: "Mechrevo WUJIE14X"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mechrevo_WUJIE14X"
license: "GFDL-1.3-or-later"
categories: ["Mechrevo"]
revision: 884282
updated: "2026-09-03"
---

# Mechrevo WUJIE14X

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | PS/2 | Yes |
| Keyboard | PS/2 | Yes |
| GPU | `1002:1900` | Yes |
| Webcam (Infrared) | `04f2:b7dd` | Yes |
| Ethernet | `1f0a:6801` | Yes |
| Bluetooth | `8087:0029` | Yes |
| Audio | `1002:1640` | Yes |
| Wi-Fi | `8086:2723` | Yes |
| TPM |  | Yes |

The *Mechrevo WUJIE 14X* series encompasses several retail models featuring different processors and aesthetics. At least three variations are known to exist:

- **Mechrevo WUJIE 14XA**: Powered by an AMD Ryzen 7 8845HS processor.
- **Mechrevo WUJIE 14XA Blizzard Edition** (or 暴风雪, *Baofengxue* in Chinese): Also powered by an AMD Ryzen 7 8845HS processor.
- **Mechrevo WUJIE 14X**: Powered by an Intel Core Ultra 7 155H processor.

The former two models share identical hardware specifications, with the only distinction being their colorway. **This page primarily focuses on these first two models.**

## Installation

### Disable secure boot

[Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) is enabled by default. Since the installation medium does not support it, press `Esc` repeatedly during startup to access UEFI setup and disable it.

### Ethernet controller

The RJ-45 Ethernet controller, Motorcomm YT6801, is supported natively [since Linux 7.0](https://lwn.net/Articles/1046068/) via a glue driver. If you don't require the Wake On Lan feature, no additional drivers are needed.

Older kernels require installation of [tuxedo-yt6801-dkms-git](https://aur.archlinux.org/packages/tuxedo-yt6801-dkms-git/) (AUR).

## Accessibility

The UEFI interface is a generic version from AMI (American Megatrends) that can be controlled with either a keyboard or a mouse, which should also make it relatively straightforward for OCR apps to parse.

To switch boot devices, repeatedly press `Del` during startup to display a boot menu. This menu can be navigated using the arrow keys, and a selection can be made with `Enter`.

> **Note:** Nevertheless, considering that Mechrevo does not specifically focus on accessibility, it is recommended that the OS installation be performed with the assistance of a sighted user.

This laptop is not equipped with diagnostic LEDs.

## Firmware

[fwupd](Fwupd.md) supports updating the UEFI CA (UEFI revocation database).

### BIOS / EC

[Official support site (Chinese only)](https://gwqd.mechrevo.com/service/) provides BIOS/EC firmware upgrades.

> **Note:** However, the update utility runs only on Windows, which may necessitate the temporary installation of [a dual-boot system](Dual_boot_with_Windows.md) to apply firmware updates.

### SSD

The firmware of the pre-installed Crucial SSD can be upgraded. See [Solid state drive#Crucial](Solid_state_drive.md#crucial) for details.

> **Tip:** As an alternative to the bootable ISO, [micron-storage-executive-cli](https://aur.archlinux.org/packages/micron-storage-executive-cli/) (AUR) provides a command-line method for firmware upgrades and also offers additional SSD information.

## Hardware control

On Windows, the pre-installed UWP application, *Mechrevo Control Console*, is used to control features such as keyboard backlighting, performance/thermal profiles, as well as battery charging speed and limits. Under Arch Linux, various workarounds are available.

### Platform drivers

Because WUJIE14X utilizes a Tuxedo-compatible motherboard, the necessary platform drivers can be acquired by installing either [tuxedo-drivers-nocompatcheck-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-nocompatcheck-dkms/) (AUR) or [mechrevo-drivers-dkms](https://aur.archlinux.org/packages/mechrevo-drivers-dkms/) (AUR) (*Recommended*).

These packages provide essential drivers for controlling various peripherals, and are also a dependency for some of the tools mentioned below.

### Unified control

[TUXEDO Control Center](https://github.com/tuxedocomputers/tuxedo-control-center) ([tuxedo-control-center-bin](https://aur.archlinux.org/packages/tuxedo-control-center-bin/) (AUR)) can be used to manage most hardware features, including the keyboard backlight, fans, battery modes, and performance profiles. For those seeking an all-in-one package, it is the best available alternative to *Mechrevo Control Console*.

> **Note:** However, when using the [amd-pstate](CPU_frequency_scaling.md#amd_pstate) governor, there is an unconfirmed bug where its daemon process, `tccd`, may repeatedly reset the governor to `performance`. This leads to **increased power consumption on battery and reduced battery life**.
>
> If you encounter this issue, consider the alternative solutions below.

There are several community-developed control utilities that unlock additional hardware control interfaces, listed in [#See also](Mechrevo_WUJIE14X.md#see-also).

### Fan

[tuxedo-rs](https://github.com/AaronErhardt/tuxedo-rs) provides the ability to control cooling fan speeds and configure fan curves.

You can install [tailor-hwcaps](https://aur.archlinux.org/packages/tailor-hwcaps/) (AUR) to view fan speed and temperature sensor data, and install either [tailor-cli](https://aur.archlinux.org/packages/tailor-cli/) (AUR) or [tailor-gui](https://aur.archlinux.org/packages/tailor-gui/) (AUR) (GUI) to set the fan curves.

### Platform profile

Platform Profile, also known as *Fn Mode* or *Thermal Mode*, is used to control the system's overall power consumption and thermal performance. On WUJIE14X, the Platform Profile includes three levels: *Office / Quiet*, *Gaming / Balanced*, and *Turbo / Performance*.

> **Note:** Unlike on other devices, the Platform Profile on WUJIE14X is implemented through [more than a dozen hardware calls](https://gist.github.com/w568w/b2fc5f9d1f4dff13efe751abec27b396) initiated directly from userspace. Consequently, no single system interface exists to switch the profile. Each hardware call must be reverse-engineered and replicated from scratch.

Aside from using TUXEDO Control Center, there is currently no other reliable method for switching between the profiles.

### Battery charging control

#### Charge voltage

The battery control interface is implemented under `/sys/devices/platform/tuxedo_keyboard/charging_profile/` by the [#Platform drivers](Mechrevo_WUJIE14X.md#platform-drivers).

To view the available charging modes:

```
$ cat /sys/devices/platform/tuxedo_keyboard/charging_profile/charging_profiles_available
high_capacity balanced stationary
```

To set a charging mode:

```
# echo mode > /sys/devices/platform/tuxedo_keyboard/charging_profile/charging_profile
```

> **Note:** The *mode* serves as a hint for the charging voltage offset rather than dictating it directly. The effective voltage is ultimately determined by a combination of the current battery temperature, estimated battery life and the real-time current. [Discussion](https://gist.github.com/w568w/957976b59906e0ce5d6c13ad342e1593?permalink_comment_id=6255970#gistcomment-6255970).

#### Charge limit

This model supports a configurable maximum charge limit. However, because no user-space software implements this interface, the threshold must be configured via ACPI calls.

First install [acpi_call](https://archlinux.org/packages/?name=acpi_call) (or [acpi_call-lts](https://archlinux.org/packages/?name=acpi_call-lts) for LTS kernel, [acpi_call-dkms](https://archlinux.org/packages/?name=acpi_call-dkms) for other [kernels](Kernel.md)) and load the [kernel module](Kernel_module.md):

```
# modprobe acpi_call
```

Set the *threshold*, which should be an integer between 60 and 100:

```
# echo \_SB.INOU.ECRW 0x07b9 threshold > /proc/acpi/call
```

The *threshold* takes effect immediately. Verify the effectiveness by checking the charging status:

```
$ upower -i /org/freedesktop/UPower/devices/battery_BAT0
```

You should notice that the `percentage` is less than 100% while the `state` is `fully-charged`.

> **Note:** A logic flaw in the Mechrevo BIOS/EC firmware causes certain internal registers to be initialized with invalid values on some machines, making writing to the register fail to control the charge limit. Refer to [this discussion](https://gist.github.com/w568w/957976b59906e0ce5d6c13ad342e1593) or [#Charge limit setting has no effect](Mechrevo_WUJIE14X.md#charge-limit-setting-has-no-effect) for a workaround.

### Keyboard backlight

The keyboard backlight has three brightness levels: *off*, *low*, and *high*. The state can always be cycled using `Fn+F6`.

After installing and loading [acpi_call](https://archlinux.org/packages/?name=acpi_call), the backlight can also be controlled by writing to the EC register.

To set the brightness:

```
# echo '\_SB.INOU.ECRW 0x078c brightness' > /proc/acpi/call
```

To read the current value:

```
# echo '\_SB.INOU.ECRR 0x078c' > /proc/acpi/call
# cat /proc/acpi/call
```

Vaild *brightness* values are:

- `0x11`: Backlight off
- `0x31`: Backlight low
- `0x51`: Backlight high

> **Note:** [Reverse-engineering](https://gist.github.com/w568w/b2fc5f9d1f4dff13efe751abec27b396) has shown that the automatic backlight activation (e.g., on keypress) and timeout features on Windows are implemented entirely in software by the `GCUService` service. This functionality is **not handled by the hardware**.

## Facial authentication

The infrared camera on this laptop functions correctly. Install [Howdy](Howdy.md) for facial recognition similar to Windows Hello.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+F1` | Yes | Yes | `XF86Sleep` |
| `Fn+F2` | No | Yes | *Win Lock*³ |
| `Fn+F3` | Yes | Yes | `XF86Display` |
| `Fn+F4` | Yes | Yes | `XF86RFKill` |
| `Fn+F5` | Yes | Yes | `XF86TouchpadToggle`³ |
| `Fn+F6` | Yes | Yes | `XF86KbdLightOnOff`³ |
| `Fn+F7` | Yes | Yes | `XF86AudioMute` |
| `Fn+F8` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F9` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F10` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F11` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F12` | Yes | Yes | `Insert` |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.
3. These key codes were not directly captured; they are inferred based on [XF86keysym.h](https://cgit.freedesktop.org/xorg/proto/x11proto/tree/XF86keysym.h) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-17—SSL error\] and `libinput debug-events`. Further testing is required to confirm.

## Troubleshooting

### Wake up immediately from sleeping

After [suspending to idle](Power_management/Suspend_and_hibernate.md), the laptop might immediately wake up. You can disable certain wake-up signals from the Embedded Controller (EC) by adding the [kernel parameter](Kernel_parameters.md) `acpi.ec_no_wakeup=1`.

### Charge limit setting has no effect

On some units, writing a threshold to `0x07b9` succeeds but does not stop the battery from charging. This is caused by an invalid *Stored Limit* in the EC firmware.

The workaround temporarily changes an EC state value to make the firmware enable the gate and copy the *Live Limit* into the *Stored Limit*.

> **Warning:** This procedure writes undocumented EC registers and has only been tested on the WUJIE 14XA. First [upgrade the BIOS/EC firmware](Mechrevo_WUJIE14X.md#bios--ec) to `N.1.14MRO19` with EC 2.08, `N.1.14MRO50` with EC 2.12, or a later compatible version.

1. With the `acpi_call` module loaded, set the desired threshold as described in [#Charge limit](Mechrevo_WUJIE14X.md#charge-limit).
2. Read the value from the *State* register `0x07c3`:
   ```
   # echo '\_SB.INOU.ECRR 0x07c3' > /proc/acpi/call
   # cat /proc/acpi/call
   ```
3. Temporarily set the *State* register to `0x04` for two seconds, then restore its original value:
   ```
   # echo '\_SB.INOU.ECRW 0x07c3 0x04' > /proc/acpi/call
   # sleep 2
   # echo '\_SB.INOU.ECRW 0x07c3 original_value' > /proc/acpi/call
   ```
4. Verify that the *Live Limit* still contains the selected threshold:
   ```
   # echo '\_SB.INOU.ECRR 0x07b9' > /proc/acpi/call
   # cat /proc/acpi/call
   ```
5. Then verify that the *Charging-limit Gate* is set:
   ```
   # echo '\_SB.INOU.ECRR 0x0742' > /proc/acpi/call
   # gate=$(tr -d '\0' < /proc/acpi/call)
   # (( gate & 0x04 )) && echo enabled || echo disabled
   ```

If it prints `enabled`, the charge limit setting should take effect now.

## See also

- [w568w's reverse-engineering and discussions on WUJIE14XA](https://gist.github.com/w568w/b2fc5f9d1f4dff13efe751abec27b396)
- [sund3RRR's fixes and tweaks](https://github.com/sund3RRR/mechrevo14X-linux)
- [LongSang01's custom control center and research notes](https://github.com/LongSang01/wujie14X-Linux-Driver)
- [minortex's custom control center](https://github.com/minortex/mech-forza-control)
- [Linux hardware probe results](https://linux-hardware.org/?probe=1131e76e30)
