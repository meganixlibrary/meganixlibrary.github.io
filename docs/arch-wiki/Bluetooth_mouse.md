---
title: "Bluetooth mouse"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bluetooth_mouse"
license: "GFDL-1.3-or-later"
categories: ["Mice", "Bluetooth"]
revision: 886731
updated: "2026-10-04"
---

# Bluetooth mouse

**Related articles**

- [Bluetooth](Bluetooth.md)
- [Mouse polling rate](Mouse_polling_rate.md)

This article describes configuration & troubleshooting steps specific to Bluetooth mice. The information here builds on the main [Bluetooth](Bluetooth.md) article, and assumes the user has already followed any installation, configuration, or troubleshooting from that article.

## Configuration

### Apple Magic Mouse scroll speed

If the scroll speed is too slow, you can try

```
# modprobe -r hid_magicmouse
# modprobe hid_magicmouse scroll_acceleration=1 scroll_speed=55
```

Scroll speed can be set from 0 to 63.

If the speed suits you, you can make the change permanent in `/etc/modprobe.d/`

`/etc/modprobe.d/hid_magicmouse.conf`
```
options hid_magicmouse scroll_acceleration=1 scroll_speed=55
```

### Apple Magic Mouse middle click

If you find the middle click to be too finicky, you can disable it

```
# modprobe -r hid_magicmouse
# modprobe hid_magicmouse emulate_3button=0
```

If this setting suits you, you can make the change permanent in `/etc/modprobe.d/`

`/etc/modprobe.d/hid_magicmouse.conf`
```
options hid_magicmouse emulate_3button=0
```

### Mouse pairing and dual boot

When dual booting Windows and Linux, you may find yourself having to re-pair your Bluetooth mouse again and again. This will happen every time you switch OS, because when you pair your device, your Bluetooth service generates a unique set of pairing keys. And the core reason is that the set of pairing keys cannot be shared between the two OS.

First, your computer stores the Bluetooth device's mac address and pairing key. Second, your Bluetooth device stores your computer's mac address and the matching key. This usually works fine, but the mac address for your Bluetooth port will be the same on both Linux and Windows (it is set on the hardware level). However, when you re-pair the device in Windows or Linux, it generates a new key. That key overwrites the previously stored key on the Bluetooth device. Windows overwrites the Linux key and vice versa.

To fix the problem, see [Bluetooth#Dual boot pairing](Bluetooth/pairing.md#dual-boot-pairing).

if using a Bluetooth LE device use [this](https://gist.github.com/5shekel/8b4998a69903438a6aac2f01a44463d3) python script, slightly edited to adapt for arch, originally discussed on [\[1\]](https://unix.stackexchange.com/a/413831).

## Troubleshooting

### Mouse lag

If you experience mouse lag you can try to increase the polling rate. See [Mouse polling rate](Mouse_polling_rate.md) for more information.

You can try to set the minimum/maximum latency for the mouse in BlueZ [\[2\]](https://bbs.archlinux.org/viewtopic.php?pid=1860951#p1860951):

Add or modify the following section in `/var/lib/bluetooth/mac-of-your-adapter/mac-of-your-mouse/info` (adapt the path accordingly):

```
[ConnectionParameters]
MinInterval=6
MaxInterval=9
Latency=44
Timeout=216
```

Also, you can use `hcitool` (in [bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools)) to change latency parameters of the device:

```
# HANDLE="$(hcitool con | grep '<Bluetooth Mouse mac address>' | awk '{print $5}')"  # get the device handle
# hcitool lecup --handle $HANDLE --latency 0 --min 6 --max 8
```

Note that this method is only effective for the current connection. If the mouse gets disconnected, you will need to execute again.

Alternatively, you can change the default latency settings via debugfs. See `/sys/kernel/debug/bluetooth/hci0/conn_{latency,{min,max}_interval}` .

This example will solve the lag problems, but you must un pair and pair the mouse:

```
# echo 0 > /sys/kernel/debug/bluetooth/hci0/conn_latency
# echo 6 > /sys/kernel/debug/bluetooth/hci0/conn_min_interval
# echo 7 > /sys/kernel/debug/bluetooth/hci0/conn_max_interval
```

### Problems with the USB dongle

If you have trouble with your USB dongle, you may also want to try:

```
# modprobe -v rfcomm
```

At this point, you should get an hci0 device with:

```
# hcitool dev
```

Sometimes the device is not active right away. Try starting the interface with:

```
# hciconfig hci0 up
```

and searching for devices as shown above.

### Mouse always disconnects

If the mouse stops working but works again after restarting bluetooth, or the mouse seemingly keeps "falling asleep" after a couple of seconds of inactivity (which is the case for at least some models of Dell XPS 13 [\[3\]](https://web.archive.org/web/20220118101210/https://fueledonbacon.com/popos-bluetooth-autosuspend-problem/)), you may need to [disable USB autosuspend](Power_management.md#usb-autosuspend) for the selected device.

The issue may also lie in the device timeout and HID settings. See [#Thinkpad Bluetooth Laser Mouse problems](Bluetooth_mouse.md#thinkpad-bluetooth-laser-mouse-problems).

If you are using a Logitech device, this issue may be resolved by following the procedure in [#Problems with the Logitech BLE mouse (M557, M590, M720, anywhere mouse 2, etc)](Bluetooth_mouse.md#problems-with-the-logitech-ble-mouse-m557-m590-m720-anywhere-mouse-2-etc).

### Thinkpad Bluetooth Laser Mouse problems

If you are experiencing that your Thinkpad Bluetooth Laser Mouse rapidly connects and then (after a few milliseconds) disconnects again every few seconds (when you move the mouse or press a button), try pairing it with the code `0000` instead pairing without a code.

If the above is unhelpful, the issue may be in the device timeout settings. Edit/create the file `/etc/bluetooth/input.conf` and apply the following changes:

```
# Configuration file for the input service
```

```
# This section contains options which are not specific to any
# particular interface
[General]

# Set idle timeout (in seconds) before the connection will be disconnect and
# the input device is removed.
# Defaults: 0 (disabled)
IdleTimeout=0

# Enable HID protocol handling in userspace input profile
# Defaults to true (Use UHID instead of kernel HIDP)
UserspaceHID=true
```

These changes will prevent device timeout in order to remain connected. The second setting enables userspace HID handling for Bluetooth devices. However, both should be set this way by default. Restart `bluetooth.service` to test changes. You also may need a reboot and to re-pair the device.

### Kensington Expert Wireless Trackball problems

The Kensington Expert Wireless Trackball has default polling rates in the 200ms range, which make it laggy. To fix that, add or modify the `[ConnectionParameters]` section in `/var/lib/bluetooth/mac-of-your-adapter/mac-of-your-mouse/info` (adapt the path according to your mouse bluetooth address) as shown above, especially lower the latency to a small number or even `0`.

### Problems with the Logitech BLE mouse (M557, M590, M720, anywhere mouse 2, etc)

This section also applies to some Keychron BLE devices (M6 mouse, [some keyboards](https://gist.github.com/andrebrait/961cefe730f4a2c41f57911e6195e444?permalink_comment_id=5243165#gistcomment-5243165), etc).

In some case, the mouse is paired but not moving when used. The device add to be trusted and unblocked. First of all open a terminal and run `bluetoothctl`

1. Power off the bluetooth:
   ```
   [bluetooth] # power off
   ```
2. Power on the bluetooth, then enable the pairing method on the mouse if needed:
   ```
   [bluetooth] # power on
   ```
3. List the available bluetooth devices, you have to copy the mouse device ID *XX:XX:XX:XX:XX:XX*:
   ```
   [bluetooth] # scan on
   ```
4. Unpair the device if already paired:
   ```
   [bluetooth] # remove XX:XX:XX:XX:XX:XX
   ```
5. Put device in pairing mode (typically by long pressing a button). It will be detected by scan and displayed. Mind that the device ID may have changed (slightly), so copy the device ID shown by the scan.
6. **Trust** the device:
   ```
   [bluetooth] # trust XX:XX:XX:XX:XX:XX
   ```
7. Pair the mouse with the computer:
   ```
   [bluetooth] # pair XX:XX:XX:XX:XX:XX
   ```
8. Connect the computer with the mouse:
   ```
   [bluetooth] # connect XX:XX:XX:XX:XX:XX
   ```
9. **Unblock** the device control:
   ```
   [M585/M590] # unblock
   ```
10. Power the bluetooth off and on.

If the mouse does not work directly, just power off and power on the mouse.

In some cases, it may also be necessary to load the `uhid` [kernel module](Kernel_module.md).

### Corsair Dark Core RGB Pro fails to pair

The mouse is found by a scan, but `pair` fails with `org.bluez.Error.AuthenticationCanceled` after about 30 seconds, and a plain `connect` drops after a few seconds. In a `btmon` capture the SMP pairing exchange completes, but no `Encryption Change` event follows `LE Start Encryption`.

The mouse advertises LE 2M PHY support, but the link stalls when the adapter has the 2M PHY enabled. Limit the adapter to the 1M PHY. First check the current selection:

```
# btmgmt phy
```

Then pass the *Selected phys* list again without `LE2MTX`, `LE2MRX`, `LECODEDTX` and `LECODEDRX`, for example:

```
# btmgmt phy BR1M1SLOT BR1M3SLOT BR1M5SLOT EDR2M1SLOT EDR2M3SLOT EDR2M5SLOT EDR3M1SLOT EDR3M3SLOT EDR3M5SLOT LE1MTX LE1MRX
```

Remove the device with `bluetoothctl remove` if it is already listed, put the mouse in pairing mode (switch it off, hold the profile button behind the scroll wheel and move the switch to *BT*) and pair it again.

> **Note:**
> - The kernel re-enables the 2M and Coded PHYs every time the adapter is powered on, so the command has to be run again after each boot or Bluetooth toggle, e.g. from a [systemd](Systemd.md) service. See [\[4\]](https://github.com/Carlos12001/corsair-dark-core-rgb-pro-bluetooth-fix) for an example service and the packet captures.
> - All LE devices on the adapter are then limited to the 1M PHY.
> - Tested with an Intel AX201 adapter and BlueZ 5.87.

## See also

- [BlueZ settings storage](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/settings-storage.txt)
