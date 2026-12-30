---
title: "Bluetooth: Bluetooth serial"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bluetooth#Bluetooth_serial"
license: "GFDL-1.3-or-later"
categories: ["Bluetooth"]
revision: 887931
updated: "2026-10-15"
part_of: "Bluetooth.md"
---

# Bluetooth: Bluetooth serial

To get Bluetooth serial communication working on Bluetooth-to-Serial modules (HC-05, HC-06) do the following steps:

**Pair** your Bluetooth device using `bluetoothctl` as described [above](pairing.md).

Install [bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools), as it provides certain functionality which is missing from newer tools.

Bind paired device MAC address to tty terminal:

```
# rfcomm bind rfcomm0 MAC_address_of_Bluetooth_device
```

Now you can open `/dev/rfcomm0` for serial communication:

```
$ picocom /dev/rfcomm0 -b 115200
```
