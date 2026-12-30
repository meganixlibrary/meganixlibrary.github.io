---
title: "ThinkPad mobile Internet"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ThinkPad_mobile_Internet"
license: "GFDL-1.3-or-later"
categories: ["Lenovo", "Modems"]
revision: 886527
updated: "2026-10-01"
---

# ThinkPad mobile Internet

Many Lenovo ThinkPads come with a mobile broadband modem. By inserting a SIM card into the modem, it is possible to use a cellular network to connect to the internet.

## ModemManager-handled devices

Newer Quectel modems (for example, the Quectel EM120R-GL on X13 Gen2, X1C Gen9, T14 Gen 2 AMD) can be set by [ModemManager](Mobile_broadband_modem.md#modemmanager) and managed with [NetworkManager](NetworkManager.md).

[Install](Help/Reading.md#installation-of-packages) [modemmanager](https://archlinux.org/packages/?name=modemmanager), then [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `ModemManager.service`.

### FCC unlock

> **Note:** Since release 1.18.4, the ModemManager daemon no longer automatically performs the FCC unlock procedure, refer to [Mobile broadband modem#FCC locking](Mobile_broadband_modem.md#fcc-locking)

On some devices (including Quectel and Sierra Wireless modems), the modem will be in an *fcc-lock* state. You can recognize this problem if running `mmcli -m 0` shows a state of `fcc-locked`, or if attempting to enable the modem (`mmcli -m 0 -e`) returns an `Invalid transition` error.

You need to find the modem device: known devices are `/dev/ww*` and `/dev/cdc*`. Alternatively, search the kernel log for `wwan` or `WDM`.

#### Quectel modems

A locked modem can be confirmed with the following command:

`# mbimcli -p -d device -v --quectel-query-radio-state`
```
...
 >>>>>>   RadioState = 'fcc-locked'
...
```

You can then unlock the modem:

```
# mbimcli -p -d device -v --quectel-set-radio-state=on
```

Then you can enable the modem:

```
$ mmcli --modem 0 --enable
```

#### Sierra Wireless modems

For a Sierra Wireless modem, you can manually clear the FCC lock using `qmicli`:

```
# qmicli -p -d device --dms-set-fcc-authentication
```

To have ModemManager handle this automatically on boot, link the official unlock script using the modem's Vendor and Product ID (e.g., `1199:9071` for the EM7455):

```
# ln -sft /etc/ModemManager/fcc-unlock.d /usr/share/ModemManager/fcc-unlock.available/1199:9071
```

#### Lenovo tools

Alternatively: The [lenovo-wwan-unlock](https://aur.archlinux.org/packages/lenovo-wwan-unlock/) (AUR) package provides a service to automatically perform the FCC unlock for the Fibocom L860R+, Fibocom FM350 5G, Quectel RM520N-GL, Quectel EM160R-GL, Quectel EM061K, Quectel EM05-CN modems based on the [official Lenovo tool](https://github.com/lenovo/lenovo-wwan-unlock).

### Configuring ModemManager-handled devices

This can be set via CLI or GUI.

You can use NetworkManager's *nm-connection-editor* to add a new *Mobile Broadband* connection and follow the prompts to configure your connection.

Or as an example on KDE Plasma:

- In *System Settings > Connections* click the plus sign in the lower right corner to create a new link
- Select *Mobile Broadband > Create*
- *Set up mobile broadband connection > any GSM device*
- *Country > country_code*
- *Provider > provider_name*
- *Select your plan > My plan is not listed*
- *APN > apn.number*

> **Note:** You may be able to find the provider and APN in Windows under *Settings > Network and Internet > Cellular Network > Carrier Settings*: provider can be found in *Active Network*, and the APN can be found in *Internet APN > Default Access Point > Views*

## QMI protocol modems

### Requirements

The broadband modems in older ThinkPads use the QMI modem protocol — see ["an introduction to libqmi"](https://sigquit.wordpress.com/2012/08/20/an-introduction-to-libqmi/) by a ModemManager developer for more information. These modems will show up as `/dev/cdc-wdm` on the filesystem.

It is not possible to initialize a QMI modem for use on Linux. Use Windows to activate the modem using [Lenovo's activation app](https://support.lenovo.com/us/en/downloads/migr-68495) (or web search for "Lenovo mobile broadband" for the correct app for your modem). The modem will not work until it has been correctly initialized using the app.

### Procedure

[Install](Help/Reading.md#installation-of-packages) the [libqmi](https://archlinux.org/packages/?name=libqmi) package, which provides the `qmicli` and `qmi-network` programs. Also install [net-tools](https://archlinux.org/packages/?name=net-tools) for the helper script, which uses the `ifconfig` command.

Said [helper script](https://github.com/penguin2716/qmi_setup/blob/master/qmi_setup.sh) for `qmi-network` is available on GitHub. Save the script to somewhere in your `$PATH`, then review the script and make it [executable](Help/Reading.md#make-executable). The values of some of the variables might need to be changed, especially `WWAN_DEV` which can be found via `ip a` (device name start with `ww`).

Load the kernel modules `qmi_wwan` and `qcserial`:

```
# modprobe qmi_wwan
# modprobe qcserial
```

Also read the README on the [GitHub page of the QMI helper](https://github.com/penguin2716/qmi_setup) for any further prerequisites. In particular, you may need to set the APN provided by your cellular internet provider in `/etc/qmi-network.conf`.

`/etc/qmi-network.conf`
```
APN=foo.bar.net
```

Finally, running `qmi_setup.sh start` should start the cellular internet connection.

## Gobi modems

This method is an alternative for some [QMI modems](ThinkPad_mobile_Internet.md#qmi-protocol-modems).

First of all you need to make sure what model your modem is. Open your ThinkPad's backplate and look for an IC or FCC ID. For this example we are going to use GOBI2000 (IC: 2723A-GOBI2000, FCC ID: J9CGOBI2000-L)

Enable your modem device from you BIOS I/O settings.

Download the driver installer executable from <https://support.lenovo.com/us/en/downloads/ds001302> and extract it with Wine. It will unpack the drivers to `~/.wine/drive_c/DRIVERS/WWANQL`. The unpacker will prompt you to install the drivers automatically after unpacking, but if you need the installer again it is `GobiInstaller.msi` in previously mentioned folder. The installer will in turn unpack the firmware images to `~/.wine/drive_c/Program\ Files\ \(x86\)/QUALCOMM/Images/Lenovo`.

Now refer to the reference information on what firmware you want/need. Generally you are good to go with the Generic UMTS and Default Firmware (Forlders 6 an UMTS).

[Install](Help/Reading.md#installation-of-packages) [gobi-loader](https://aur.archlinux.org/packages/gobi-loader/) (AUR). Now copy the 3 previous firmware files to `/lib/firmware/gobi` (if the folder does not exist, create it). Insert your sim card to the port found under your battery pack and restart. Your modem should now show up in your network manager.

> **Tip:** Some firmwares are provided by the [gobi-firmware](https://aur.archlinux.org/packages/gobi-firmware/) (AUR) package.

See: <https://www.thinkwiki.org/wiki/Qualcomm_Gobi_2000>

## Getting around BIOS-level whitelist restrictions

In newer ThinkPad models, it is normally impossible to swap the LTE modem for a supported one due to BIOS-level restrictions ("whitelists" of allowed M.2 expansion cards) implemented in all modern Lenovo laptops. However, a method has been found to configure any Sierra Wireless EM73xx/EM74xx modem to "evade" the whitelist checks, so these modems can be used normally.

We will assume the model to be `Sierra Wireless EM7455` here.

### Settings for Sierra Wireless EM7455

#### General description

Use `AT!CUSTOM="FASTENUMEN",0` AT command to disable the modem's *USB fast enumeration* feature. The modem will take a significantly longer time to appear on the USB bus and the firmware will "miss" the modem at boot time.

Alternatively, use `AT!CUSTOM="FASTENUMEN",2` to selectively enable *USB fast enumeration* for warm boots only. The modem will reappear faster on S3 resume but still evade the whitelist checks on regular boots *and* reboots (the mechanism of this effect is not fully clear to the author).

This comes with a downside: because the firmware does not "see" the modem, it will not export the [WWAN rfkill](Network_configuration/Wireless/tips-and-tricks.md#rfkill-caveat) but instead it will unconditionally assert the `W_DISABLE` pin of the M.2 slot, forcing the modem into "airplane mode". Use `AT!PCOFFEN=2` AT command to configure the modem to ignore this pin.

#### Step-by-step

Boot the laptop with the stock modem in place and WWAN card access enabled in BIOS setup.

Suspend the laptop (make sure it is configured to use S3).

Hot-swap the stock Fibocom modem with the Sierra Wireless one, then resume. Whitelists are not consulted at S3 resume.

Check that the modem is present on the USB bus:

`# lsusb`
```
<...>
Bus 001 Device 004: ID 1199:9071 Sierra Wireless, Inc.
<...>
```

Remember the VID (vendor ID) of the modem (`1199` in this example).

[Stop](Help/Reading.md#control-of-systemd-units) `ModemManager.service` if it is running.

Optionally, update the modem firmware with the `qmi-firmware-update` tool:

```
# cd /path/to/extracted/firmware
# qmi-firmware-update -d 1199 -u *.cwe *.nvu
```

> **Note:** The device may need to be set to usb composition 6 first. To do this, run the command to set the usb composition and power cycle the modem (see next steps).

Change the modem's USB composition to enable AT command ports:

```
# qmicli -d /dev/cdc-wdm1 --dms-swi-set-usb-composition=8
```

Power-cycle the modem as advised by `qmicli`:

```
# qmicli -d /dev/cdc-wdm1 --dms-set-operating-mode=offline
# qmicli -d /dev/cdc-wdm1 --dms-set-operating-mode=reset
```

Wait for the modem to reappear, then verify:

`# qmicli -d /dev/cdc-wdm1 --dms-swi-get-usb-composition`
```
[/dev/cdc-wdm1] Successfully retrieved USB compositions:
            USB composition 6: DM, NMEA, AT, QMI
        [*] USB composition 8: DM, NMEA, AT, MBIM
            USB composition 9: MBIM
```

Verify that the three serial ports `/dev/ttyUSB0`, `/dev/ttyUSB1` and `/dev/ttyUSB2` are now available (assuming you do not have any other USB-serial converters plugged in):

`# ls -l /dev/ttyUSB*`
```
crw-rw---- 1 root uucp 188, 0 Feb 14 20:11 /dev/ttyUSB0
crw-rw---- 1 root uucp 188, 1 Feb 14 20:11 /dev/ttyUSB1
crw-rw---- 1 root uucp 188, 2 Feb 14 20:11 /dev/ttyUSB2
```

Attach to `/dev/ttyUSB2` with a serial terminal emulator of your choice (e. g. `screen`):

```
# screen /dev/ttyUSB2 115200
```

Enter the AT commands (note that you do not need to type `OK`, the replies are included here as part of a session transcript):

Enable command echo (if echo is initially disabled, you will not see this command as you type it):

```
ATE1
OK
```

Unlock engineering commands:

```
AT!ENTERCND="A710"
OK
```

Check customization options (these are the author's options):

```
AT!CUSTOM?
!CUSTOM: 
             GPSENABLE          0x01
             GPSSEL             0x01
             IPV6ENABLE         0x01
             SIMLPM             0x01
             SINGLEAPNSWITCH    0x01


OK
```

Configure *USB fast enumeration* (swap `2` for `0` if you want to play it safe):

```
AT!CUSTOM="FASTENUMEN",2
OK
```

Verify, it should now show the `FASTENUMEN` option alongside others:

```
AT!CUSTOM?
!CUSTOM: 
             GPSENABLE          0x01
             GPSSEL             0x01
             IPV6ENABLE         0x01
             SIMLPM             0x01
             FASTENUMEN         0x02
             SINGLEAPNSWITCH    0x01


OK
```

Configure the modem to ignore W_DISABLE:

```
AT!PCOFFEN=2
OK
```

Verify:

```
AT!PCOFFEN?
2
   
OK
```

Reset the modem:

```
AT!RESET
OK
```

the terminal will disconnect after a while.

Wait for the modem to reappear, then verify configuration by rebooting / powering down / hard resetting the laptop.

#### Remarks

For more information (including the original thought process that led to this discovery), see these [lenovo](https://forums.lenovo.com/t5/Ubuntu/X1C-gen-6-Fibocom-L850-GL-Ubuntu-18-04/m-p/4078413?page=5#4307332) [threads](https://forums.lenovo.com/t5/Linux-Discussion/Getting-Sierra-EM7455-and-similar-to-work-on-X1C6/td-p/4326043) and this [reddit](https://www.reddit.com/r/thinkpad/comments/a3yd2j/sierra_wireless_em7455_seems_working_with_my/) thread.

You may also apply other useful configuration options described [here](https://github.com/danielewood/sierra-wireless-modems).

## Troubleshooting

Ensure that you have initialized the modem on Windows.

### WWAN/LTE GUI

Install [NetworkManager](NetworkManager.md) and [network-manager-applet](https://archlinux.org/packages/?name=network-manager-applet) to make your life easier finding the correct APN for your SIM card.

### Invalid Transition

If you get an error `Invalid Transition` when running `mmcli -m 0 -e`, it is likely you have not yet removed the [fcc-lock](https://modemmanager.org/docs/modemmanager/fcc-unlock/) on the modem. See the example commands in [#FCC unlock a Quectel modem](ThinkPad_mobile_Internet.md).

## See also

- [Thinkwiki](https://www.thinkwiki.org)
