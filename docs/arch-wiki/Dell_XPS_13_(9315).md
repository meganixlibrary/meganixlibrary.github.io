---
title: "Dell XPS 13 (9315)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_13_(9315)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 859959
updated: "2026-01-03"
---

# Dell XPS 13 (9315)

| Device | CPI/USB ID | Working? |
|---|---|---|
| GPU | `8086:46aa` | Yes |
| Audio | `8086:51cc` | Yes |
| Wi-Fi | `8086:51f0` | Yes |
| Bluetooth | `8087:0033` | Yes |
| Touchpad |  | Untested |
| Webcam | `8086:465d` | No |
| Fingerprint sensor | `27c6:63ac` | Yes |
| Fingerprint sensor | `27c6:6382` | No |
| Ambient light sensor | `8086:51fc` | Yes |

## Installation

See [Dell XPS 13 (9310)#Installation](Dell_XPS_13_(9310).md#installation).

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) for the sound card to work.

## Suspend

Suspend wakes up immediately (after 4 seconds). Changing wakeup devices in `/proc/acpi/wakeup` does not change anything. To workaround that:

```
# echo disabled > /sys/bus/i2c/devices/i2c-VEN_0488:00/power/wakeup
```

## Microphone Mute-LED Permanently On

The keyboard "F4" microphone mute key LED is permanently active, independent of the actual state. To turn the LED off you can simply write into a corresponding sysfs. Other options are \`on\`, \`follow-route\`, \`follow-mute\` - however they are not able to track the mute state.

```
# echo off > tee /sys/class/sound/ctl-led/mic/mode
```

## Fingerprint sensor

See [fprint](Fprint.md).

## Ambient light sensor

Install [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) to enable automatic brightness in Gnome.

## Webcam

See [Dell XPS 13 Plus (9320)#Webcam](Dell_XPS_13_Plus_(9320).md#webcam).

## Firmware

See [Dell XPS 13 Plus (9320)#Firmware](Dell_XPS_13_Plus_(9320).md#firmware).

## See also

- [Ubuntu 20.04 LTS Webcam and Fingerprint Driver](https://askubuntu.com/questions/1428961/dell-xps-13-webcam-not-recognized-under-ubuntu-22-04-1)
