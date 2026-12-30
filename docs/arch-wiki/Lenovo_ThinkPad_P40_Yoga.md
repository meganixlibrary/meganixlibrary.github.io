---
title: "Lenovo ThinkPad P40 Yoga"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_P40_Yoga"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845898
updated: "2025-09-01"
---

# Lenovo ThinkPad P40 Yoga

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:1916` | Yes |
| GPU (NVIDIA) | `10de:137a` | Yes |
| Wi-Fi | `8086:24f3` | Yes |
| Audio | `8086:9d70` | Yes |
| Touchpad |  | Yes |
| Touchscreen | `13d3:5248` | Yes |
| Webcam | `13d3:5248` | Yes |
| Card reader | `1217:8520` | Yes |
| Fingerprint reader | `138a:0017` | Yes |
| Bluetooth | `8087:0a2b` | Yes |
| Accelerometer |  | Yes |

## Configuration

### Automatic rotation

Install [iio-sensor-proxy-git](https://aur.archlinux.org/packages/iio-sensor-proxy-git/) (AUR). Under [GNOME](GNOME.md), rotation will happen automatically. Under [i3](I3.md), you can use this script in the background:

> **This article or section is a candidate for merging with [i3](I3.md).** **Notes:** This script is not device specific and should be added to the i3 page instead. (Discuss in [Talk:Lenovo ThinkPad P40 Yoga](https://wiki.archlinux.org/title/Talk:Lenovo_ThinkPad_P40_Yoga))

```
#!/bin/sh
# Requires https://github.com/hadess/iio-sensor-proxy

dbus-monitor --system interface=org.freedesktop.DBus.Properties,member=PropertiesChanged,path=/net/hadess/SensorProxy 2> /dev/null |
        sed -n -u -e '/string "AccelerometerOrientation"/ {n ; s/\s*variant\s*string\s*"\(.*\)"/\1/p}' |
        while read -r line ; do
                case $line in
                        right-up )
                                xrandr -o right &> /dev/null
                                ;;
                        left-up )
                                xrandr -o left &> /dev/null 
                                ;;
                        bottom-up )
                                xrandr -o inverted &> /dev/null
                                ;;
                        normal | * )
                                xrandr -o normal &> /dev/null
                                ;;
                 esac
        done
```

In order to have your touchpad, Trackpoint, touchscreen and stylus also change orientation, install [xrandr-align](https://github.com/wolneykien/xrandr-align) and run the following script at startup:

```
#!/bin/sh
# Requires https://github.com/wolneykien/xrandr-align

for input in \
        "Wacom Co.,Ltd. Pen and multitouch sensor Finger touch" \
        "Wacom Co.,Ltd. Pen and multitouch sensor Pen stylus" \
        "ETPS/2 Elantech Touchpad" \
        "ETPS/2 Elantech TrackPoint" \
        "Wacom Co.,Ltd. Pen and multitouch sensor Pen eraser" ; do
        xrandr-align monitor --input="$input" &
done
```

## See also

[Official Support page](https://support.lenovo.com/ch/en/products/Laptops-and-netbooks/ThinkPad-P-Series-laptops/ThinkPad-P40-Yoga/20GQ?LinkTrack=Solr&beta=false)

[ThinkPad P40 Yoga Platform Specifications](https://web.archive.org/web/20181205123657/http://psref.lenovo.com/syspool/Sys/PDF/Think%20Tablets%20_%20Convertibles/ThinkPad%20P40%20Yoga/ThinkPad_P40_Yoga_specs.pdf)
