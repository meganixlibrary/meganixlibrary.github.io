---
title: "Lenovo ThinkPad X200"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X200"
license: "GFDL-1.3-or-later"
aliases: ["Lenovo ThinkPad X200S"]
categories: ["Lenovo"]
revision: 831172
updated: "2025-04-05"
---

# Lenovo ThinkPad X200

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Audio | `8086:293e` | Yes |
| Bluetooth |  | Yes |
| Ethernet | `8086:10f5` | Yes |
| Fingerprint reader |  | Untested |
| GPU | `8086:2a43` | Yes |
| Keyboard |  | Yes |
| SD-card reader |  | Yes |
| Touchpad |  | Yes |
| TPM |  | Untested |
| Trackpoint |  | Yes |
| Webcam | `17ef:480c` | Yes |
| Wi-Fi | `8086:4236` | Yes |
| Wi-Fi | `8086:4237` | Yes |

## Firmware

> **Warning:** Modifying the system's firmware can be rewarding but it is also very dangerous. Proceed with caution.

### BIOS card whitelist removal

> **Warning:** Installing third-party BIOS updates from untrusted sources can potentially leave a computer with firmware-level malicious rootkits. Be careful!

Like most ThinkPads, the X200(s) / X200T has an [FCC enforced whitelist](https://support.lenovo.com/us/en/documents/migr-43693) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2021-11-13—HTTP 404\] for wireless cards. This means if a third party wireless card is installed via Mini PCIe or PCMCIA slot, the system will not boot. However, there are many individuals who modify and distribute whitelist-free BIOS updates online.

The whitelist-free BIOS for the X200(s) can be found [here](https://forums.mydigitallife.net/threads/lenovo-ibm-bioses-especially-thinkpad.5866/page-251) and the whitelist-free BIOS for the X200T can be found [here](https://forums.mydigitallife.net/threads/remove-whitelist-check-add-ids-to-break-hardware-restrictions-mod-requests.20223/page-169).

Make sure the BIOS version the system is running matches the cracked version being distributed.

For more information about BIOS flashing and system firmware, please see [Flashing BIOS from Linux](Flashing_BIOS_from_Linux.md).

### Coreboot / Libreboot

[Coreboot](https://coreboot.org/) is a fast and flexible open source firmware solution to replace the system BIOS. The ThinkPad X200 is [fully supported](https://www.fsf.org/news/libreboot-x200-laptop-now-fsf-certified-to-respect-your-freedom) by Coreboot and good documentation can be found at the Libreboot project's official [website](https://libreboot.org/). The X200s and X200 Tablet are also partially supported per the [Libreboot X200 documentation](https://www.libreboot.org/docs/hcl/x200.html#x200s).

## Fingerprint reader

[Install](Help/Reading.md#installation-of-packages) [fprint](Fprint.md). Support depends on the model variant.

## Function keys

> **Note:** Commands like [xmodmap](Xmodmap.md), xev, showkey, [dmesg](Core_utilities.md#essentials), setkeycodes can help you. See [Extra keyboard keys](Extra_keyboard_keys.md) for details.

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | Yes | No | `XF86WakeUp` |
| `Fn+PrintScreen` | Yes | Yes | `Alt+Sys_Req` |
| `Fn+ScrollLock` | No | Yes | Toggle the function of the numeric keys³ |
| `Fn+Pause` | Yes | Yes | `Ctrl+Break` |
| `Fn+Home` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+PageUp` | No | Yes | Toggles the ThinkLight on T-series laptops. |
| `Fn+End` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F2` | Yes | Yes | `XF86ScreenSaver` |
| `Fn+F3` | Yes | Yes | `XF86Battery` |
| `Fn+F4` | Yes | Yes | `XF86Sleep` |
| `Fn+F5` | Yes | Yes | `XF86WLAN` |
| `Fn+F6` | Yes | No⁴ | `XF86WebCam` |
| `Fn+F7` | Yes | Yes | `XF86Display` |
| `Fn+F8` | Yes | Yes | `XF86TouchpadToggle` |
| `Fn+F9` | No | Yes | (On Microsoft Windows) open the ThinkPad EasyEject Utility screen. |
| `Fn+F12` | Yes | Yes | `XF86Suspend` |
| `Fn+Space` | No | Yes | (On Microsoft Windows) enable the FullScreen Magnifier function. |
| `Fn+Up` | Yes | Yes | `XF86AudioStop` |
| `Fn+Left` | Yes | Yes | `XF86AudioPrev` |
| `Fn+Down` | Yes | Yes | `XF86AudioPlay` |
| `Fn+Right` | Yes | Yes | `XF86AudioNext` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
3. The number lock works and is handled in firmware. This is opaque to the software and NmLk itself is not visible to `xev`. This is not the same as the number lock found on most keyboards, where the number lock key is visible to software, but keys pressed with the number lock toggled will have the keysym of a keypad key (`7` versus `KP_7`).
4. Unmarked but documented in the hardware maintenance manual.

### Mute button

If the mute button on the keyboard is not working, then be sure to add `acpi_osi="Linux"` to the [kernel parameters](Kernel_parameters.md).

### Tablet buttons

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| Button 1 | Yes | Yes | `XF86TaskPane` |
| Button 2 | No | Yes | Possibly changes screen rotation. |
| Button 3 | No | Yes | Possibly opens a menu. |
| Button 4 | Yes | Yes | `XF86ScreenSaver` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function

#### Screen rotation

The screen rotation hardware button does not work by default. The button must first be [assigned to a free keycode](Map_scancodes_to_keycodes.md). Then it can then be utilized with a script similar to the ones below.

Keycodes can be bound to the execution of scripts in many desktop environments' settings. Environment-independent X applications also exist such as [xbindkeys](Xbindkeys.md) and [sxhkd](Sxhkd.md).

##### Sway

###### Automatic screen rotation

Besides manually switching between vertical and horizontal orientation you probably also want sway to automatically flip the screen upside down when you fold the device into tablet mode. Add this to your sway configuration file:

`~/.config/sway/config`
```
# Screen Rotation

#    First bind the input to rotate the stylus' input
#     when the display's output is rotated.
input 1386:147:Wacom_Serial_Penabled_1FG_Touchscreen_Pen map_to_output LVDS-1  

# These 2 lines rotate the screen when you enter "tablet mode"
bindswitch tablet:on exec sway output LVDS-1 transform 180                 
bindswitch tablet:off exec sway output LVDS-1 transform 0
```

###### Screen rotation button

`/usr/local/bin/sway_screen_rotation.sh`
```
#!/bin/sh
# If it's in horizontal mode, switch to vertical
#   and wise versa. 
# "90" refers to the angle of rotation, so 270 is also a valid option,
#    that depends on your own preference.
if swaymsg -t get_outputs | grep transform | grep 180; then
	sway output LVDS-1 transform 90
else 
	sway output LVDS-1 transform 180
fi
```

##### X.org

`/usr/local/bin/screen_rotation.sh`
```
#!/bin/sh

# Find the line in "xrandr -q --verbose" output that contains current screen orientation and "strip" out current orientation.
rotation="$(xrandr -q --verbose | grep 'connected' | grep -Eo  '\) (normal|left|inverted|right) \(' | grep -Eo '(normal|left|inverted|right)')"

# Using current screen orientation proceed to rotate screen and input tools.
case "$rotation" in
    normal)
    # rotate to the left
    xrandr -o left
    xsetwacom set "Serial Wacom Tablet WACf004 stylus" rotate ccw
    xsetwacom set "Serial Wacom Tablet WACf004 eraser" rotate ccw
    ;;
    left)
    # rotate to normal
    xrandr -o normal
    xsetwacom set "Serial Wacom Tablet WACf004 stylus" rotate none
    xsetwacom set "Serial Wacom Tablet WACf004 eraser" rotate none
    ;;
esac
```

## Hard disk shock protection

The ThinkPad X200 comes with an integrated 2-axis accelerometer providing the possibility of parking the hard drive's disk heads preventing from data loss due to heavy shocks. See [HDAPS](Hard_Drive_Active_Protection_System.md) for details. It may be necessary to set correct [invert parameter](Hard_Drive_Active_Protection_System.md#invert-module-parameter).

## Power management

> **Note:** There is a useful [blog post](https://web.archive.org/web/20160611135814/http://orschiro.blogspot.com/2013/06/linux-powersaving-measures.html) describing possible measures to reduce power consumption of a X200T to almost 7 Watt.

To set up an efficient power saving environment, install the [tlp](https://archlinux.org/packages/?name=tlp) package. A detailed guide how to implement a simplistic power saving environment based upon TLP can be found [here](https://web.archive.org/web/20161024122518/http://www.robert.orzanna.de/simplistic-powersaving-with-systemd-service-files-and-udev-rules/).

Fan-control software can be used to further reduce power consumption.

Investigate [Powertop](Powertop.md) and the [powerstat-git](https://aur.archlinux.org/packages/powerstat-git/) (AUR) package from AUR for more information on measuring actual power consumption.

See [Power saving](Power_management.md) for additional tips.

## Screen calibration

### Loading the correct ICC colour profile

Download [x200.icc](https://github.com/yuvadm/dotfiles/raw/x200s/.color/icc/x200.icc) and move it to `~/.color/icc`. Load the profile with [xcalib](https://archlinux.org/packages/?name=xcalib) as follows:

```
$ /usr/bin/xcalib -d :0 ~/.color/icc/x200.icc
```

### Calibrating the digitizer

If the stylus happens to be working very imprecisely, the screen may be in need of calibration. Installing [xinput_calibrator](https://aur.archlinux.org/packages/xinput_calibrator/) (AUR) and running the following command will begin the calibration process.

```
# xinput_calibrator --device "Serial Wacom Tablet WACf004 stylus"
```

To save the calibration settings, create a config file at `/etc/X11/xorg.conf.d/99-calibration.conf` with the settings provided by xinput_calibrator.

## Wireless internet

The Thinkpad X200 and X200 Tablet can have any of the following wireless cards supplied by the factory:

- Condor Peak 1x2 HMC WIFI
- EchoPeak 1X2 HMC RUSSIA SKU (WiMAX/WIFI5150) for Russia
- Intel Centrino Wireless-N 1000, Advanced-N 6200, Advanced-N + WiMAx 6250, Ultimate-N 6300
- Intel WiFi Link 5100, 5300
- Intel WiMAX/WiFi Link 5150, 5350
- ThinkPad 11b/g/n Wireless LAN Mini-PCI Express Adapter II, III

All of which are supported by [linux-firmware](https://archlinux.org/packages/?name=linux-firmware).

If connectivity problems such as a slow connection or aborts are experienced, especially when connected to a [WPA2 Enterprise](Network_configuration/Wireless/authentication.md#wpa2-enterprise) network, then try to load the iwlwifi module with the options `11n_disable=1`, `11n_disable=2`, `swcrypto=1`, `bt_coex_active=0`. There is no clear recommendation which of these options to be used as for some users `11n_disable=1` already solves the problem sufficiently, for others `bt_coex_active=0`. See [Wireless network configuration#iwlwifi](Network_configuration/Wireless/troubleshooting-drivers-and-firmware.md#iwlwifi) for more detailed instructions.

## Troubleshooting

### Libreboot uneven backlight brightness problem

In some CCFL display panel libreboot fails to detect the correct PWM brightness value resulting in uneven backlight [(summary)](https://libreboot.org/faq.html#the-backlight-is-darker-on-the-left-side-of-the-screen-when-lowering-the-brightness-on-my-thinkpad-x200x200sx200t-t400-t500-r400-w500-r500-and-other-intel-laptops). To fix this, you need to flash libreboot version 20210522 or newer [(download)](https://rsync.libreboot.org/testing/) (warning libreboot 20210522 has a grub font & restart bug, altough shutdown is okay).

### Failed to execute '/usr/sbin/inputattach'

If you see the above error in your logs, copy `/usr/lib/udev/rules.d/70-wacom.rules` to `/etc/udev/rules.d/70-wacom.rules` and comment out SUBSYSTEM of inputattach.

### System feels unresponsive

If your system feels unresponsive and lagging, you can try creating a file called `/etc/modprobe.d/drm_kms.conf`:

```
options drm_kms_helper poll=N
```

### Backlight fails to activate after system resume

On rare occasions the backlight may not activate after resuming. See [Problem with display remaining black after resume](https://www.thinkwiki.org/wiki/Problem_with_display_remaining_black_after_resume) for possible workarounds.

### PM device: Resume from hibernation error: Failed to restore -19

This is likely to be related to the tpm_tis and tpm modules not being properly unloaded before hibernation. These modules are required by the device listed in the error as 00:0a:

```
# dmesg | grep 00:0a
[    0.377877] pnp 00:0a: Plug and Play ACPI device, IDs PNP0c31 (active)
[   10.746742] tpm_tis 00:0a: 1.2 TPM (device-id 0x1020, rev-id 6)
[   10.746751] tpm_tis 00:0a: Intel iTPM workaround enabled
[   10.866734] tpm_tis 00:0a: TPM is disabled/deactivated (0x6)
```

To unload the module create the following executable file called `/usr/lib/systemd/system-sleep/tpm.sh`, assuming the use of the systemd hibernation procedure:

```
#!/bin/sh
case $1/$2 in
  pre/*)
    echo "Going to $2..."
    modprobe -r tpm
    modprobe -r tpm_tis
    ;;
  post/*)
    echo "Waking up from $2..."
    modprobe tpm
    modprobe tpm_tis
    ;;
esac
```

### mei_me 0000:00:03.0: suspend

If you are seeing this error, a workaround is to blacklist the `mei` and `mei_me` modules. More information can be found [here](https://bbs.archlinux.org/viewtopic.php?pid=1314282#p1314282).

### pciehp 0000:00:1c.1:pcie04: Cannot add device at 0000:03:00

See [#mei_me 0000:00:03.0: suspend](Lenovo_ThinkPad_X200.md#mei_me-000000030-suspend).

### Uhhuh. NMI received for unknown reason 30.

The Thinkpad X200 is known to report the following error on resume from hibernation or suspension:

```
Uhhuh. NMI received for unknown reason 30.
Dazed and confused, but trying to continue
Do you have a strange power saving mode enabled?
```

In this case you can disable the high precision event timer (HPET) by adding "nohpet" to your [GRUB](GRUB.md) kernel parameter line.

### High pitched noises

The X200(s) is prone to high pitched, low volume noises originating from the CPU, usually in low power scenarios. One proved solution to this is to disable CPU power control in the BIOS.

High pitched noises may also be emitted from the display's inverter board on CCFL models. This is normal behavior and may or may not be present depending on how much energy the installed display draws.

For more information see [\[1\]](https://www.thinkwiki.org/wiki/Problem_with_high_pitch_noises).

## See also

- [Thinkpad X200, X200s, X200si, X201, X201i, and X201s Hardware Maintenance Manual (12th ed)](https://download.lenovo.com/ibmdl/pub/pc/pccbbs/mobiles_pdf/x200_x200s_x200si_x201_x201i_x201s_hmm_en_43y6632_11.pdf)
- [ThinkPad X200 Tablet and X201 Tablet Hardware Maintenance Manual (5th ed)](https://download.lenovo.com/pccbbs/mobiles_pdf/45n3683_04.pdf)
- Linux Hardware Database: [Thinkpad X200 (All)](https://linux-hardware.org/?view=computers&model=ThinkPad+X200+%28All%29)
- Linux Hardware Database: [Thinkpad X200 Tablet (All)](https://linux-hardware.org/?view=computers&model=ThinkPad+X200+Tablet+%28All%29)
- Thinkwiki: [X200 Overview](https://www.thinkwiki.org/wiki/Category:X200)
- Thinkwiki: [X200 Tablet Overview](https://www.thinkwiki.org/wiki/Category:X200_Tablet)
- ThinkWiki: [How to reduce power consumption](https://www.thinkwiki.org/wiki/How_to_reduce_power_consumption)
- Trinity.moe: [Thinkpad X200 Tablet](https://trinity.moe/x200t/)
