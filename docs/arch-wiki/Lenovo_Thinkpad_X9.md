---
title: "Lenovo Thinkpad X9"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Thinkpad_X9"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 884071
updated: "2026-08-31"
---

# Lenovo Thinkpad X9

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| ForcePad |  | Yes |
| TouchScreen |  | Yes |
| Stylus |  | Yes |
| GPU | `8086:64a0` | Yes |
| Webcam |  | No |
| IR camera |  | No |
| Audio | `8086:a828` | Yes |
| Wi-Fi | `8086:a840` | Yes |
| NPU | `8086:643e` | Yes |
| Bluetooth | `8086:a876` | Yes |
| Fingerprint reader | `06cb:019d` | Yes |
| Ambient light sensor |  | Yes |
| Thunderbolt 4 | `8086:a831` | Yes |
| TPM |  | Yes |

> **Note:** The 14-inch model and the 15-inch model are two different models designed by two different teams. They do not use the same firmware release package. The following description may not apply to certain models.

## ForcePad

For 14" Sensel touchpad, you can adjust haptic feedback using [hid-tools](https://archlinux.org/packages/?name=hid-tools):

```
# hid-feature set /dev/hidraw1 -f b0000 <value 1-100>
```

and click force with:

```
# hid-feature set /dev/hidraw1 -f d0000 <value 1-3>
```

The device reverts to default settings after reboot. We can make it permanent through udev rules:

`etc/udev/rules.d/99-sensel.rules`
```
SUBSYSTEM=="hidraw", ACTION=="add", ENV{ID_VENDOR_FROM_DATABASE}=="Cirtech (UK) Ltd", RUN+="/usr/bin/hid-feature set /dev/%k -f b0000 50", RUN+="/usr/bin/hid-feature set /dev/%k -f d0000 1"
```

## TouchScreen

Same as [#ForcePad](Lenovo_Thinkpad_X9.md#forcepad).

## Stylus

Same as [#ForcePad](Lenovo_Thinkpad_X9.md#forcepad).

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order to make the sound card working.

## Power Management

There are typically battery charging adjustments available for ThinkPad laptops.

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

## Ambient Light Sensor

This model needs [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel) and [linux-firmware-other](https://archlinux.org/packages/?name=linux-firmware-other) for the ambient light sensors.

## Webcam

Certain models feature a MIPI camera (Sony IMX471 sensor) connected to the Intel IPU7 interface. Unlike standard USB webcams, this requires a complex driver stack and is not yet supported out-of-the-box.

### Kernel Support

The camera sensor driver is yet to be upstreamed, but for now can be installed using DKMS ([imx471-dkms-git](https://aur.archlinux.org/packages/imx471-dkms-git/) (AUR)) with at least Linux kernel 6.19.

After install, you can verify the module is loaded with `$ lsmod | grep imx471`

### User Space

The proprietary Intel HAL is currently difficult to setup on Arch. An alternative is using [libcamera](Libcamera.md)'s SoftISP, which processes the raw sensor data on the GPU or CPU.

There is a caveat that picture quality is currently worse than the proprietary stack.

1. Install [libcamera](https://archlinux.org/packages/?name=libcamera)
2. Install [pipewire-libcamera](https://archlinux.org/packages/?name=pipewire-libcamera) to bridge the camera to [PipeWire](PipeWire.md).

You can check if your camera is working with `$ qcam`.

#### WirePlumber configuration

[WirePlumber](WirePlumber.md) may not monitor libcamera devices by default. Create the following configuration file to force it.

`~/.config/wireplumber/wireplumber.conf.d/10-libcamera.conf`
```
wireplumber.profiles = {
  main = {
    monitor.libcamera = required
  }
}
```

[Restart](Help/Reading.md#control-of-systemd-units) the `wireplumber.service pipewire.service` [user units](Systemd/User.md).

> **Tip:** You can enable pipewire support in [Firefox](Firefox.md) by going to `about:config` and setting `media.webrtc.camera.allow-pipewire` to *true*

## IR Camera

Same as [Webcam](Webcam_setup.md). The driver for the IR camera sensor (HM1092) is not available yet.

## Firmware

Can be updated via [fwupd](Fwupd.md) or the official bootable ISO updater provided by Lenovo.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | Yes | No | `KEY_WAKEUP` |
| `Fn+Esc` | No³ | Yes | *Enables Fn lock* |
| `Fn+F1` | Yes³ | Yes | `KEY_MUTE` |
| `Fn+F2` | Yes | Yes | `KEY_VOLUMEDOWN` |
| `Fn+F3` | Yes | Yes | `KEY_VOLUMEUP` |
| `Fn+F4` | Yes³ | Yes | `KEY_F20`⁴ *Mutes microphone* |
| `Fn+F5` | Yes | Yes | `KEY_BRIGHTNESSDOWN`⁵ |
| `Fn+F6` | Yes | Yes | `KEY_BRIGHTNESSUP`⁵ |
| `Fn+F7` | Yes | Yes | `KEY_SWITCHVIDEOMODE`⁴ |
| `Fn+F8` | No | Yes | *Toggles ACPI platform profile* |
| `Fn+F9` | Yes³ | Yes | *SW_CAMERA_LENS_COVER⁴ Toggles integrated camera* |
| `Fn+F10` | Yes | Yes | `KEY_SYSRQ`⁴ |
| `Fn+F11` | Yes | Yes | `KEY_LINK_PHONE`⁴ |
| `Fn+F12` | Yes | Yes | `KEY_BOOKMARKS`⁴ |
| `Fn+End` | Yes | Yes | `KEY_INSERT` |
| `Fn+B` | Yes | No | `KEY_LEFTCTRL`+`KEY_PAUSE` |
| `Fn+P` | Yes | No | `KEY_PAUSE` |
| `Fn+K` | Yes | No | `KEY_SCROLLLOCK` |
| `Fn+H` | No | No | *switch to performance profile* |
| `Fn+M` | No | No | *switch to balanced profile* |
| `Fn+L` | No | No | *switch to low power profile* |
| `Fn+Up` | Yes | Yes | `KEY_PAGEUP` |
| `Fn+Down` | Yes | Yes | `KEY_PAGEDOWN` |
| `Fn+Left` | Yes | No | `KEY_HOME` |
| `Fn+Right` | Yes | No | `KEY_END` |
| `Fn+S` | Yes | No | `KEY_LEFTALT`+`KEY_SYSRQ` |

1. The key is visible via `evtest` and similar tools
2. The physical key has a symbol on it, which describes its function
3. An LED indicates the state of this switch
4. This event is handled by "ThinkPad Extra Buttons"
5. This event is handled by "Video Bus"

`Fn` and `LeftCtrl` can be swapped in the BIOS menu. The keycaps are the same size, so they could theoretically also be swapped to match the BIOS setting.

As of BIOS version N4DET32W (1.15 on the X9-14), the "Fool proof FN Ctrl" feature is enabled by default and `Fn+C`, `Fn+V` and some other act as `LeftCtrl+C` etc…

## Fingerprint sensor

Fingerprint sensor is located on the power button, reported as "Synaptics Sensors".

The fingerprint reader works out of the box using [fprintd](https://archlinux.org/packages/?name=fprintd). See [Fprint](Fprint.md).
