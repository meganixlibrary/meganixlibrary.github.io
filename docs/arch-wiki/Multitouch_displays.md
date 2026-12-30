---
title: "Multitouch displays"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Multitouch_displays"
license: "GFDL-1.3-or-later"
categories: ["Displays"]
revision: 853739
updated: "2025-11-22"
---

# Multitouch displays

Multitouch devices are handled by the `hid-multitouch` module, see [kernel modules](Kernel_module.md).

## Configuration (USB devices)

Find the vendor ID (VID) and product ID (PID) for your touchscreen using `lsusb`:

`$ lsusb`
```
...
Bus 004 Device 002: ID 0eef:725e D-WAV Scientific Co., Ltd 
...
```

Here, VID=0eef (eGalax) and PID=725e. Now, get the MT_CLASS\_\* definitions from [\[1\]](https://git.kernel.org/pub/scm/linux/kernel/git/hid/hid.git/tree/drivers/hid/hid-multitouch.c). Currently vendor specific classes are available for 3M Cypress and eGalax. If none of this matches your device, you can try to experiment with the other MT_CLS\_\*. In this example

```
#define MT_CLS_EGALAX                           0x0103
```

You need to convert MT_CLS\_\* to decimal (In this case, 0x0103 is 259 in decimal).

After loading the `hid-multitouch`, see [Kernel modules](Kernel_module.md), you need to pass the devices' options with

```
# echo BUS VID PID MT_CLASS_* > /sys/module/hid_multitouch/drivers/hid\:hid-multitouch/new_id
```

In this example, the touchscreen is an USB device, so BUS=4 and the previous command looks like this:

```
# echo 4 0eef 725e 259 > /sys/module/hid_multitouch/drivers/hid\:hid-multitouch/new_id
```

Reboot. If the touchscreen is detected you should submit your devices' details (relevant `lsusb` line) to the [linux-input mailing list](http://vger.kernel.org/vger-lists.html#linux-input).

If the touchscreen is not working properly, you may need to install a specific driver for your touchscreen, see [#Drivers](Multitouch_displays.md#drivers).

## Rotating the touch screen

Store and mark [\[2\]](https://gist.githubusercontent.com/anonymous/b5728d68bb8808454cb6/raw/1882d23b273fc1b341a8b7afa1f2649fceff4574/gistfile1.sh) executable (call the script to see its input options).

## Drivers

> **This article or section needs expansion.** **Reason:** please use the first argument of the template to provide a brief explanation. (Discuss in [Talk:Multitouch displays](https://wiki.archlinux.org/title/Talk:Multitouch_displays))

### eGalax

The driver for eGalax touchscreens is available from the [eGalax website (archive)](https://web.archive.org/web/20191021190003/http://home.eeti.com.tw/drivers_Linux.html).

#### Invert Y-axis

If after installing the eGalax driver the Y-axis of the touchscreen is inverted, edit the file `/etc/eGTouchd.ini` and change the value of `Direction` from 0 to 2:

`/etc/eGtouchd.ini`
```
...
DetectRotation 0
Direction 2
Orientation 0
...
```

## Gestures

If you want gestures in your window manager, install [touchegg](https://archlinux.org/packages/?name=touchegg) from the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) and read its [docs](https://github.com/JoseExposito/touchegg#readme).
