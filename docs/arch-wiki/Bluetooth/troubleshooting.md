---
title: "Bluetooth: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bluetooth#Troubleshooting"
license: "GFDL-1.3-or-later"
categories: ["Bluetooth"]
revision: 887931
updated: "2026-10-15"
part_of: "Bluetooth.md"
---

# Bluetooth: Troubleshooting

> **This article or section is out of date.** **Reason:** Replace hciconfig with newer commands. (Discuss in [Talk:Bluetooth](https://wiki.archlinux.org/title/Talk:Bluetooth))

## General Troubleshooting

### Debugging

In order to debug, first [stop](../Help/Reading.md#control-of-systemd-units) `bluetooth.service`.

And then start it with the `-d` parameter:

```
# /usr/lib/bluetooth/bluetoothd -n -d
```

Another option is via the `btmon` tool.

### Deprecated BlueZ tools

Eight BlueZ tools [were deprecated](https://git.kernel.org/pub/scm/bluetooth/bluez.git/commit/?id=b1eb2c4cd057624312e0412f6c4be000f7fc3617) and removed from [bluez-utils](https://archlinux.org/packages/?name=bluez-utils), although not all of them were superseded by newer tools. The [bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools) package now provides these deprecated tools.

| Deprecated tool | Most likely replacement |
|---|---|
| [gatttool](https://manpages.debian.org/latest/bluez/gatttool.1.en.html) | btgatt-client, D-Bus Gatt API ([GattCharacteristic](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.GattCharacteristic.rst), [GattDescriptor](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.GattDescriptor.rst), [GattManager](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.GattManager.rst), [GattProfile](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.GattProfile.rst), and [GattService](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.GattService.rst)) |
| [hciattach](https://manpages.debian.org/latest/bluez/hciattach.1.en.html) | btattach |
| [hciconfig](https://manpages.debian.org/latest/bluez/hciconfig.1.en.html) | btmgmt (and bluetoothctl?) |
| [hcidump](https://manpages.debian.org/latest/bluez-hcidump/hcidump.1.en.html) | btmon (and btsnoop) |
| [hcitool](https://manpages.debian.org/latest/bluez/hcitool.1.en.html) | missing, [D-Bus Device API](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.Device.rst) available |
| [rfcomm](https://manpages.debian.org/latest/bluez/rfcomm.1.en.html) | missing, implement with D-Bus [Profile](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.Profile.rst)/[ProfileManager](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.ProfileManager.rst) API? |
| [ciptool](https://manpages.debian.org/latest/bluez/ciptool.1.en.html) | missing, implement with D-Bus [Profile](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.Profile.rst)/[ProfileManager](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.ProfileManager.rst) API? |
| [sdptool](https://manpages.debian.org/latest/bluez/sdptool.1.en.html) | missing, functionality seems to be scattered over different D-Bus objects: [Profile](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.Profile.rst), Advertising ([LEAdvertisement](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.LEAdvertisement.rst) and [LEAdvertisingManager](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.LEAdvertisingManager.rst)), and the UUIDs arrays in [device](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.Device.rst) and [adapter](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/org.bluez.Adapter.rst). |

## Service issues

### systemd: Condition check resulted in Bluetooth service being skipped

`bluetooth.service` only requires the directory `/sys/class/bluetooth` to exist, which should be created by kernel module `bluetooth`, which is only autoloaded by `systemd-udev` if it actually finds a working Bluetooth hardware device.

If your `/sys/class/bluetooth` does not exist, check if your kernel Bluetooth module is loaded by `lsmod`. If not, and you believe you have a Bluetooth device, you can try manually starting them by [loading the Bluetooth module](../Kernel_module.md#manual-module-handling) and [restarting](../Help/Reading.md#control-of-systemd-units) `bluetooth.service`.

You should also load your corresponding kernel Bluetooth driver when loading the `bluetooth` module, most likely `btusb`, but can also be `btrtl,btintel,btbcm,bnep,btusb` etc.

Check `bluetooth.service`'s [unit status](../Help/Reading.md#control-of-systemd-units) to see whether it started.

See also [Debian Bug report logs - #853207](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=853207).

If `bluetooth.service` started successfully, there is a chance that you still cannot use Bluetooth normally (e.g. `bluetoothctl` says something like `org.Bluez.Error.NotReady` when you `scan on`). If this happens, try rebooting your computer, and double-check: whether directory `/sys/class/bluetooth` exists; whether `lsmod` includes correct Bluetooth modules; log messages in the [journal](../Systemd/Journal.md); etc. `systemd-udev` should pickup your Bluetooth hardware automatically without manual changes again.

### Bluetooth immediately waking up suspend-to-idle devices

On systems capable of [suspend-to-idle/S2idle/S0ix/Modern Standby](../Power_management/Suspend_and_hibernate.md), Bluetooth controllers will stay enabled during sleep. This will usually cause the system to [wake up immediately after going to sleep](https://bugzilla.kernel.org/show_bug.cgi?id=200039) if any Bluetooth device is connected.

To prevent this, you can disable Bluetooth completely before going to sleep - install [bluez-utils](https://archlinux.org/packages/?name=bluez-utils) and create this file:

`/etc/systemd/system/bluetooth-disable-before-sleep.service`
```
[Unit]
Description=Disable Bluetooth before going to sleep
Before=sleep.target
Before=suspend.target
Before=hybrid-sleep.target
Before=suspend-then-hibernate.target
StopWhenUnneeded=yes

[Service]
Type=oneshot
RemainAfterExit=yes

ExecStart=/usr/bin/bluetoothctl power off
ExecStop=/usr/bin/bluetoothctl power on

[Install]
WantedBy=sleep.target
WantedBy=suspend.target
WantedBy=hybrid-sleep.target
WantedBy=suspend-then-hibernate.target
```

[Enable](../Help/Reading.md#control-of-systemd-units) this service and check if Bluetooth devices disconnect when going to sleep, and whenever Bluetooth goes back up after waking up the system.

If this workaround is in use, [waking up the system with a Bluetooth mouse/keyboard](configuration.md#wake-from-suspend) will not work.

### Bluetooth turns off after logout on a headless/server system

This can have various causes:

- Both [PulseAudio](../PulseAudio.md) and [PipeWire](../PipeWire.md) run as user services by default, which are terminated once the last session ends. Enable [lingering](../Systemd/User.md#automatic-start-up-of-systemd-user-instances) for the user to fix this.
- Additionally, when running [WirePlumber](../WirePlumber.md) with [PipeWire](../PipeWire.md) (which is usually the case), WirePlumber runs a "logind-monitor" which enables Bluetooth on login and disables it on logout. See [WirePlumber#Keep Bluetooth running after logout / Headless Bluetooth](../WirePlumber.md#keep-bluetooth-running-after-logout--headless-bluetooth) for a fix.

## Adapter issues

### hcitool scan: Device not found

- On some laptops (e.g. Dell Studio 15, Lenovo Thinkpad X1) you have to switch the Bluetooth mode from HID to HCI. Install the [bluez-hid2hci](https://archlinux.org/packages/?name=bluez-hid2hci) package, then [udev](../Udev.md) should do this automatically. Alternatively, you can run this command to switch to HCI manually:

```
# /usr/lib/udev/hid2hci
```

- If the device will not show up and you have a Windows operating system on your machine, try booting it and enable the Bluetooth adapter from windows.

- Sometimes also this simple command helps:

```
# bluetoothctl power on
```

### bluetoothctl: No default controller available

First, make sure the device is not being blocked by [rfkill](../Network_configuration/Wireless/tips-and-tricks.md#rfkill-caveat). If using [USBGuard](../USBGuard.md), make sure it is not blocking the device (see [USBGuard#Allow Bluetooth controllers](../USBGuard.md#allow-bluetooth-controllers)).

Otherwise, consider the following possible causes:

- Some motherboard Bluetooth controllers have a bug which causes this. To see whether this is the issue, run `journalctl | grep hci` and check whether it contains `command tx timeout` or `Reading Intel version command failed`. If it does, power off your computer and physically unplug the power cable for a few seconds. This forces the controller to reload the firmware, unlike a standard reboot (see [bug report](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/1859592)).
- Some Intel cards (such as the 8260) are not picked up correctly by the Bluetooth service. In this case, using the deprecated [bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools) instead of [bluez-utils](https://archlinux.org/packages/?name=bluez-utils) might fix the issue.
  - Some dongles, such as the [CSR clones](troubleshooting.md#csr-dongle-0a120001), have compatibility issues at the kernel level.
- Power saving measures can cause issues, in which case adding the [kernel parameter](../Kernel_parameters.md#boot-loader-configuration) `btusb.enable_autosuspend=n` is a potential solution (see [bug report](https://bugzilla.redhat.com/show_bug.cgi?id=1573562)).

Finally, unloading and loading `btusb` without options sometimes helps to get the controller back:

```
# modprobe -r btusb
# modprobe btusb
```

### rfkill unblock: Do not unblock

If your device still soft blocked and you run [ConnMan](../ConnMan.md), try this:

```
$ connmanctl enable bluetooth
```

### Bluetooth USB dongle

If you are using a USB dongle, you should check that your Bluetooth dongle is recognized. You can do that by running `journalctl -f` as root when you have plugged in the USB dongle (or inspecting `/var/log/messages.log`). It should look something like the following (look out for hci):

```
Feb 20 15:00:24 hostname kernel: [ 2661.349823] usb 4-1: new full-speed USB device number 3 using uhci_hcd
Feb 20 15:00:24 hostname bluetoothd[4568]: HCI dev 0 registered
Feb 20 15:00:24 hostname bluetoothd[4568]: Listening for HCI events on hci0
Feb 20 15:00:25 hostname bluetoothd[4568]: HCI dev 0 up
Feb 20 15:00:25 hostname bluetoothd[4568]: Adapter /org/bluez/4568/hci0 has been enabled
```

If you only get the first two lines, you may see that it found the device but you need to bring it up. Example:

`# btmgmt`
```
[mgmt]# info
Index list with 1 item
hci0:	Primary controller
	addr 00:1A:7D:DA:71:10 version 6 manufacturer 10 class 0x000000
	supported settings: powered connectable fast-connectable discoverable bondable link-security ssp br/edr hs le advertising secure-conn debug-keys privacy static-addr
	current settings: connectable discoverable bondable ssp br/edr le secure-conn
	name Mozart
	short name

[mgmt]# select hci0
Selected index 0

[hci0]# power up
hci0 Set Powered complete, settings: powered connectable discoverable bondable ssp br/edr le secure-conn

[hci0]# info
hci0:	Primary controller
	addr 00:1A:7D:DA:71:10 version 6 manufacturer 10 class 0x1c0104
	supported settings: powered connectable fast-connectable discoverable bondable link-security ssp br/edr hs le advertising secure-conn debug-keys privacy static-addr
	current settings: powered connectable discoverable bondable ssp br/edr le secure-conn
```

Or

`# bluetoothctl`
```
[bluetooth]# show
Controller 00:1A:7D:DA:71:10 (public)
	Name: Mozart
	Alias: Mozart
	Class: 0x0000095c
	Powered: no
	Discoverable: yes
	Pairable: yes

[bluetooth]# power on
[CHG] Controller 00:1A:7D:DA:71:10 Class: 0x001c0104
Changing power on succeeded
[CHG] Controller 00:1A:7D:DA:71:10 Powered: yes

[bluetooth]# show
Controller 00:1A:7D:DA:71:10 (public)
	Name: Mozart
	Alias: Mozart
	Class: 0x001c0104
	Powered: yes
	Discoverable: yes
	Pairable: yes
```

To verify that the device was detected you can use `btmgmt` which is part of the `bluez-utils`. You can get a list of available devices and their identifiers and their MAC address by issuing:

`$ btmgmt info`
```
Index list with 1 item
hci0:	Primary controller
	addr 00:1A:7D:DA:71:10 version 6 manufacturer 10 class 0x1c0104
	supported settings: powered connectable fast-connectable discoverable bondable link-security ssp br/edr hs le advertising secure-conn debug-keys privacy static-addr
	current settings: powered connectable discoverable bondable ssp br/edr le secure-conn
```

It is possible to check the Bluetooth version as mapped to the HCI version according to the table in the [official specification](https://www.bluetooth.com/specifications/assigned-numbers/host-controller-interface/). For example, in the previous output, HCI **version 6** is Bluetooth version 4.0.

More detailed information about the device can be retrieved by using the deprecated `hciconfig`. ([bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools))

`$ hciconfig -a hci0`
```
hci0:   Type: USB
        BD Address: 00:1B:DC:0F:DB:40 ACL MTU: 310:10 SCO MTU: 64:8
        UP RUNNING PSCAN ISCAN
        RX bytes:1226 acl:0 sco:0 events:27 errors:0
        TX bytes:351 acl:0 sco:0 commands:26 errors:0
        Features: 0xff 0xff 0x8f 0xfe 0x9b 0xf9 0x00 0x80
        Packet type: DM1 DM3 DM5 DH1 DH3 DH5 HV1 HV2 HV3
        Link policy: RSWITCH HOLD SNIFF PARK
        Link mode: SLAVE ACCEPT
        Name: 'BlueZ (0)'
        Class: 0x000100
        Service Classes: Unspecified
        Device Class: Computer, Uncategorized
        HCI Ver: 2.0 (0x3) HCI Rev: 0xc5c LMP Ver: 2.0 (0x3) LMP Subver: 0xc5c
        Manufacturer: Cambridge Silicon Radio (10)
```

#### Audio devices start to skip at short distance from dongle

If other devices share the same USB host, they can [interrupt communication with audio devices](https://bbs.archlinux.org/viewtopic.php?pid=1440161#p1440161). Make sure it is the only device attached to its bus. For example:

`$ lsusb`
```
Bus 002 Device 002: ID 0a12:0001 Cambridge Silicon Radio, Ltd Bluetooth Dongle (HCI mode)
Bus 002 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 001 Device 004: ID 048d:1345 Integrated Technology Express, Inc. Multi Cardreader
Bus 001 Device 003: ID 0424:a700 Standard Microsystems Corp. 2 Port Hub
Bus 001 Device 002: ID 8087:0024 Intel Corp. Integrated Rate Matching Hub
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
```

#### CSR dongle 0a12:0001

The device `ID 0a12:0001 Cambridge Silicon Radio, Ltd Bluetooth Dongle (HCI mode)` has a regression bug, and currently only works in the kernel version 5.17 and \< 6.0. For more information, see [Kernel Bug 60824](https://bugzilla.kernel.org/show_bug.cgi?id=60824).

### Logitech Bluetooth USB dongle

There are Logitech dongles (ex. Logitech MX5000) that can work in two modes: Embedded and HCI. In embedded mode dongle emulates a USB device so it seems to your PC that you are using a normal USB mouse/keyoard.

If you hold the little red button on the USB mini-receiver it will enable the other mode after 3-5 seconds.

Alternatively, you can install the [bluez-hid2hci](https://archlinux.org/packages/?name=bluez-hid2hci) package. When you connect your Logitech dongle it will automatically switch.

### Foxconn / Hon Hai / Lite-On Broadcom device

Some of these devices require the firmware to be flashed into the device at boot.

Some firmware is available when searching for [broadcom](https://aur.archlinux.org/packages?K=broadcom) on the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), a notable package being [broadcom-bt-firmware](https://aur.archlinux.org/packages/broadcom-bt-firmware/) (AUR), which provides the files for [multiple cards](https://github.com/winterheart/broadcom-bt-firmware/blob/master/DEVICES.md).

Alternatively, the firmware can be converted from a Microsoft Windows *.hex* file into a *.hcd* using [hex2hcd](https://github.com/jessesung/hex2hcd) (which is installed with [bluez-utils](https://archlinux.org/packages/?name=bluez-utils)).

In order to get the right *.hex* file, try searching the device vendor:product code obtained with *lsusb*, for example:

```
Bus 002 Device 004: ID 04ca:2006 Lite-On Technology Corp. Broadcom BCM43142A0 Bluetooth Device
```

or

```
Bus 004 Device 004: Id 0489:e031 Foxconn / Hon Hai
```

Alternatively, boot into Windows (a virtual machine installation will suffice) and get the firmware name from the Device Manager utility. If you want to know the model of your device but cannot see it in *lsusb*, you might see it in *lsusb -v* as `iProduct`.

The *.hex* file can be extracted from the downloaded Windows driver without having to run Windows for it. Download the right driver, for example [Bluetooth Widcomm](https://web.archive.org/web/20210225164755/http://www.fujitsupc.com/downloads/mobile/BLUETOOTH_WIDCOMM_V6.5.0.3100_WIN7-32_FPC46-1771-01.EXE). Depending on the format, extracting the files might need [unrar](https://archlinux.org/packages/?name=unrar) or [cabextract](https://archlinux.org/packages/?name=cabextract). To find out which of the many *.hex* files is the right one for you, look in the file `Win32/bcbtums-win7x86-brcm.inf` and search for `[RAMUSBE031.CopyList]`, where `E031` should be replaced with the product code (the second hex number in *lsusb*) of your device in upper-case. Underneath you should see the file name of the right *.hex* file.

Once you have the *.hcd* file, copy it into `/lib/firmware/brcm/BCM.hcd` - this filename is suggested by [dmesg](../Core_utilities.md#essentials) and it may change in your case so check your *dmesg* output in order to verify. Then reload the *btusb* module:

```
# rmmod btusb
# modprobe btusb
```

The device should now be available. See [BBS#162688](https://bbs.archlinux.org/viewtopic.php?id=162688) for information on making these changes persistent.

### Intel combined Wi-Fi and Bluetooth cards

See [Wireless network configuration#Bluetooth coexistence](../Network_configuration/Wireless/troubleshooting-drivers-and-firmware.md#bluetooth-coexistence).

### Mediatek MT7921 or MT7961 on dual boot with windows

On dual boot systems, if Bluetooth firmware versions are different for Windows and Linux, the Bluetooth adapter is not working after rebooting to Windows.

The best way to prevent this is updating the Bluetooth drivers (especially firmware) with latest version for each OS.

If you cannot find the latest version driver (or firmware) for Windows, you can copy the latest firmware file `/usr/lib/firmware/mediatek/BT_RAM_CODE_MT7961_1_2_hdr.bin.xz` from Arch Linux and extract to Windows (e.g. `C:\WINDOWS\system32\DRIVERS\`, you can find the firmware file path in the device manager on Windows).

### Adapter disappears after suspend/resume

First, find vendor and product ID of the adapter. For example:

`$ lsusb -tv`
```
/:  Bus 01.Port 1: Dev 1, Class=root_hub, Driver=xhci_hcd/12p, 480M
    ID 1d6b:0002 Linux Foundation 2.0 root hub
    ...
    |__ Port 3: Dev 3, If 0, Class=Wireless, Driver=btusb, 12M
        ID 8087:0025 Intel Corp.
    |__ Port 3: Dev 3, If 1, Class=Wireless, Driver=btusb, 12M
        ID 8087:0025 Intel Corp.
    ...
```

In this case, the vendor ID is 8087 and the product ID is 0025.

Then, use [usb_modeswitch](https://archlinux.org/packages/?name=usb_modeswitch) to reset the adapter:

```
# usb_modeswitch -R -v vendor_ID -p product_ID
```

## Pairing and connectivity issues

### Computer is not visible

Enable discoverable mode if your computer cannot be discovered from your phone:

```
# bluetoothctl discoverable on
```

Verify that discoverable mode is on:

`# bluetoothctl show`
```
	Powered: yes
	Discoverable: yes
	Pairable: yes
```

> **Note:** Check `DiscoverableTimeout` and `PairableTimeout` in `/etc/bluetooth/main.conf`.

If the computer still does not show up, try changing the device class in `/etc/bluetooth/main.conf` as follows:

```
# Default device class. Only the major and minor device class bits are
# considered.
#Class = 0x000100 # Computer Type (from default config)
Class = 0x100100 # (Object-Transfer Service & Computer Type)
```

> **Note:** In some cases, `Class` in `main.conf` gets overridden after device initialization, so set the class directly with `hciconfig hci0 class 100100`.

A user reported that this was the only solution to make their computer visible for their phone. LG TVs (and some others) are discoverable from their audio devices, so using `000414` (the soundbar class) will make such devices appear.

See <https://bluetooth-pentest.narod.ru/software/bluetooth_class_of_device-service_generator.html> to generate Bluetooth device/service classes.

### Device connects, then disconnects after a few moments

[A bug](https://github.com/bluez/bluez/issues/1330) introduced in BlueZ 5.83 (still present as of 5.86) causes a disconnection after an extraneous authentication attempt is made and fails. This bug appears to only affect devices with multipoint support[\[4\]](https://github.com/bluez/bluez/issues/1743#issuecomment-3690606230). A temporary workaround is to [restart](../Help/Reading.md#control-of-systemd-units) `bluetooth.service`. On KDE Plasma, killing or disabling KDE Connect can stop the issue.

If you see messages like the following in the journal, and your device fails to connect or disconnects shortly after connecting:

```
bluetoothd: Unable to get connect data for Headset Voice gateway: getpeername: Transport endpoint is not connected (107)
bluetoothd: connect error: Connection refused (111)
```

This may be because you have already paired the device with another operating system using the same Bluetooth adapter (e.g., dual-booting). Some devices cannot handle multiple pairings associated with the same MAC address (i.e., Bluetooth adapters). Follow instructions on [#Dual boot pairing](pairing.md#dual-boot-pairing) for solving this issue.

### Device does not show up in scan

Some devices using Bluetooth low energy do not appear when scanning with bluetoothctl, for example the [Logitech MX Master](../Logitech_MX_Master.md). You can use `transport le` to scan it.

`# bluetoothctl`
```
[bluetooth]# menu scan
[bluetooth]# transport le
[bluetooth]# back
[bluetooth]# scan on
[bluetooth]# devices
...
Device XX:XX:XX:XX:XX:XX DA V2 X <---- low energy device here
```

Another way to connect them is by installing [bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools), then [start](../Help/Reading.md#control-of-systemd-units) `bluetooth.service` and do:

`# bluetoothctl`
```
[NEW] Controller (MAC) myhostname [default]

[bluetooth]# power on
[CHG] Controller (MAC) Class: 0x0c010c
Changing power on succeeded
[CHG] Controller (MAC) Powered: yes

[bluetooth]# scan on
Discovery started
[CHG] Controller (MAC) Discovering: yes
```

In another terminal:

```
# hcitool lescan
```

Wait until your device shows up, then `Ctrl+c` hcitool. bluetoothctl should now see your device and pair normally.

### No BLE device can be discovered with Intel Corp. AX200 Bluetooth

It seems that BLE passive scan is broken on this device. See [upstream bug report](https://community.intel.com/t5/Wireless/AX200-Passive-BLE-scan-linux/m-p/1227456) for more details.

### Cannot reconnect after sleep

You may notice that you cannot automatically reconnect to a device after it goes to sleep, or after the computer wakes from suspend.

You would for example notice the following errors in your logs:

```
bluetoothd[487]: Authentication attempt without agent
bluetoothd[487]: Access denied: org.bluez.Error.Rejected
```

This could be because the device is not marked as *trusted*. See [#Pairing](pairing.md).

## Device-specific issues

### Bluetooth mouse lags / disconnect / does not respond

See [Bluetooth mouse#Troubleshooting](../Bluetooth_mouse.md#troubleshooting).

### Audio device fails to connect with br-connection-profile-unavailable

A Bluetooth audio device will fail to connect if pipewire (rather than pulseaudio-bluetooth) is being used, but an instance of pipewire is not running. [Start](../Help/Reading.md#control-of-systemd-units) the `pipewire.service` [user unit](../Systemd/User.md) or play some audio to start the pipewire daemon, then try to connect the audio device again.

### Interference between headphones and mouse

If you experience audio stuttering while using a Bluetooth mouse and keyboard simultaneously, you can try the following as referenced in #23 <https://bugs.launchpad.net/ubuntu/+source/bluez/+bug/424215>

```
# hciconfig hci0 lm ACCEPT,MASTER
# hciconfig hci0 lp HOLD,SNIFF,PARK
```

### Continually connect/disconnect with TP-LINK UB400 and Xbox controller

Use the settings below:

`/etc/bluetooth/main.conf`
```
...
[General]
JustWorksRepairing = always
FastConnectable = true
Class = 0x000100
...
[GATT]
ReconnectIntervals=1,1,2,3,5,8,13,21,34,55
AutoEnable=true
...
```

Then [restart](../Help/Reading.md#control-of-systemd-units) the `bluetooth.service`.

You can see relevant [discussion on xpadneo](https://github.com/atar-axis/xpadneo/issues/166) but the xpadneo driver is not needed.

## File transfer issues

### gnome-bluetooth

If you see this when trying to enable receiving files in bluetooth-properties:

```
Bluetooth OBEX start failed: Invalid path
Bluetooth FTP start failed: Invalid path
```

Then make sure that the [XDG user directories](../XDG_user_directories.md) exist.

### Cannot receive transferred files due to symlink

If incoming file transfers fail on an an otherwise functional Bluetooth connection, the problem may be due to symlinks in your file transfer path. Logs like this would appear in the journal:

```
Jun 18 11:18:13 ember obexd[3338969]: open(/home/me/.cache/obexd/MOC740): Operation not permitted (1)
```

If the path shown in the error message contains a symlink, then obexd by default [will not accept it](https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/obexd/plugins/filesystem.c#n90). The behavior can be overridden on initialization using a [drop-in file](../Systemd.md#drop-in-files) for the `obex.service` [user service](../Systemd/User.md):

`~/.config/systemd/user/obex.service.d/10-symlink.conf`
```
[Service]
ExecStart=
ExecStart=/usr/lib/bluetooth/obexd --symlinks
```

Then [reload](../Help/Reading.md#control-of-systemd-units) the *systemd* manager configuration of the calling user and [restart](../Help/Reading.md#control-of-systemd-units) the `obex.service` user unit.
