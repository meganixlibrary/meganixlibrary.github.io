---
title: "Mobile broadband modem"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mobile_broadband_modem"
license: "GFDL-1.3-or-later"
aliases: ["USB 3G Modem", "WWAN"]
categories: ["Modems"]
revision: 887674
updated: "2026-10-13"
---

# Mobile broadband modem

**Related articles**

- [Category:Modems](Category/Modems.md)

A number of mobile phone carriers around the world offer internet access via [mobile broadband](https://en.wikipedia.org/wiki/Mobile_broadband) (e.g. LTE, UMTS, EDGE, GSM, etc.).

This article focuses on [mobile broadband modems](https://en.wikipedia.org/wiki/Mobile_broadband_modem) in the format of portable USB devices and mini PCIe cards. For standalone mobile broadband routers, simply [connect to them](Network_configuration.md) using an interface they provide (e.g. Ethernet or Wi-Fi).

## Device identification

[Install](Help/Reading.md#installation-of-packages) [usbutils](https://archlinux.org/packages/?name=usbutils).

Examine the output of:

```
$ lsusb
```

and

```
$ lspci -nn
```

which will show the vendor and product IDs of the device. Note that some devices will show *two* different product IDs at different times as explained below.

> **Note:**
> - PCIe adapters that expose themselves as USB devices will show up in `lsusb` instead of `lspci`.
> - For PCIe-only Intel XMM7360/Fibocom L850-GL, see [Intel XMM 7360](Intel_XMM_7360.md).

## Mode switching

### From mass storage mode

Often these devices will have two modes (1) USB flash memory storage (2) USB modem. The first mode, sometimes known as ZeroCD, is often used to deliver an internet communications program for another operating system and is generally of no interest to Linux users. Additionally some have a slot into which the user can insert an additional flash memory card.

A useful utility for switching these devices into modem mode is [usb_modeswitch](https://archlinux.org/packages/?name=usb_modeswitch). It ships with [udev rules](Udev.md) `/usr/lib/udev/rules.d/40-usb_modeswitch.rules` that contain entries for many devices, which it will switch to modem mode upon insertion.

When a device is switched, its product ID may change to a different value. The vendor ID will remain unchanged. This can be seen in the output of `lsusb`.

Some devices are supported in the USB serial kernel module called `option` (named after the "Option" devices, but not limited to just those) and may be used without *usb_modeswitch*.

> **Tip:** An alternative is to use `eject /dev/sr1`.

### From router mode

> **This article or section needs expansion.** **Reason:** Add instructions for switching these devices to "modem mode". (Discuss in [Talk:Mobile broadband modem](https://wiki.archlinux.org/title/Talk:Mobile_broadband_modem))

Depending on the device, it may expose an Ethernet [network interface](Network_configuration.md#network-interfaces) or provide Wi-Fi. In that case you will need to have the [interface up](Network_configuration.md#enabling-and-disabling-network-interfaces). If the device has a [DHCP](Network_configuration.md#network-managers) server, you can use a DHCP client to match it. Otherwise, you will have to have some knowledge about the network the device expects. Such information might be obtained from its behavior in another OS. Or by searching the web. Or from the drivers, and other information, stored in the initial USB flash memory storage (ZeroCD). Some Huawei HiLink devices, for example, sometime operate at 192.168.8.0/24, with a gateway at 192.168.8.1. They also might have a web interface at <http://192.168.8.1>.

## Modem mode

In general, at this point you should note if [mode switching](Mobile_broadband_modem.md#mode-switching) left you with additional `/dev/ttyUSB*` serial device and a `ww*` [network interface](Network_configuration.md#network-interfaces). You can do that with [journalctl](Systemd/Journal.md) or by shell commands such as:

```
$ ls /dev/ttyUSB*
$ ip link
```

### Remove the PIN

First of all use your SIM card in a normal phone and disable the PIN request if present. If the SIM card asks the PIN wvdial will not work.

Failing that, you can use *mmcli* (provided by [modemmanager](https://archlinux.org/packages/?name=modemmanager)) or AT commands, to unlock the SIM card.

#### Using mmcli

First, list the modems and find the modem's index:

```
$ mmcli -L
```

Look for `/org/freedesktop/ModemManager1/Modem/MODEM_INDEX`.

Find the SIM card index:

```
$ mmcli -m MODEM_INDEX
```

Just as with the modem index, look for `primary sim path: /org/freedesktop/ModemManager1/SIM/SIM_INDEX`.

Unlock the SIM card:

```
$ mmcli --sim=SIM_INDEX --pin=PIN
```

Remove the requirement for PIN:

```
$ mmcli --sim=SIM_INDEX --pin=PIN --disable-pin
```

#### Using AT commands

Follow the instructions in <https://unix.stackexchange.com/a/313878>.

### Connection

To connect to the mobile network, use one of the following methods.

> **This article or section needs expansion.** **Reason:** Explain what protocol[\[1\]](https://gist.github.com/Juul/e42c5b6ec71ce11923526b36d3f1cb2c#some-background-on-protocols)[\[2\]](https://unix.stackexchange.com/questions/523321/difference-between-ppp-qmi-and-at-commands) is used by each software and which should be preferred. (Discuss in [Talk:Mobile broadband modem](https://wiki.archlinux.org/title/Talk:Mobile_broadband_modem))

#### ModemManager

[ModemManager](https://modemmanager.org/) is a system daemon which controls WWAN devices and connections.

[Install](Help/Reading.md#installation-of-packages) the [modemmanager](https://archlinux.org/packages/?name=modemmanager) and [usb_modeswitch](https://archlinux.org/packages/?name=usb_modeswitch) packages.

[Start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `ModemManager.service`.

Use [mmcli(1)](https://man.archlinux.org/man/mmcli.1) to communicate with the modem.

The simplest way to establish a connection is to use *mmcli'*s `--simple-connect` option.

First, list the modems and find the modem's index:

```
$ mmcli -L
```

Look for `/org/freedesktop/ModemManager1/Modem/MODEM_INDEX`.

Next connect to the mobile network. For example:

```
$ mmcli -m MODEM_INDEX --simple-connect="apn=internet.myisp.example"
```

Replace `internet.myisp.example` with your ISP's provided [APN](https://en.wikipedia.org/wiki/Access_Point_Name). If a user name and password is required, set them accordingly:

```
$ mmcli -m MODEM_INDEX --simple-connect="apn=internet.myisp.example,user=user_name,password=password"
```

> **Note:**
> - IP connectivity on broadband networks is subtly different from wireless or wired LAN networks. For LTE modems, [ModemManager documentation](https://modemmanager.org/docs/modemmanager/ip-connectivity-setup-in-lte-modems/) provides a good explanation that might be helpful for troubleshooting.
> - ModemManager only establishes a connection between the modem and the mobile network. Once connected, ModemManager will request to use a specific IP setup method in the connected bearer: either `ppp` (so the user should launch `pppd` on the reported serial port), or `static` (so the user should manually configure IP settings on the reported network interface), or `dhcp` (so the user should run a [DHCP](Network_configuration.md#network-managers) client on the reported network interface. Instead of all this manual setup, it's suggested to [use NetworkManager](Mobile_broadband_modem.md#networkmanager).
> - The [network interface](Network_configuration.md#network-interfaces) name will start with `ww`, e.g. `wwp0s20u8i2`.
> - ModemManager does not save modem configuration, i.e. it does not have anything like connection profiles. The modem will need to be configured each time it is attached. If persistent configuration is desired, [use NetworkManager](Mobile_broadband_modem.md#networkmanager).

To disconnect from the mobile network run:

```
$ mmcli -m MODEM_INDEX --simple-disconnect
```

See also [mmcli(1) § EXAMPLES](https://man.archlinux.org/man/mmcli.1#EXAMPLES).

> **Tip:** [modem-manager-gui](https://archlinux.org/packages/?name=modem-manager-gui) provides a graphical front-end for ModemManager. It allows sending/ receiving SMS and USSD codes, shows modem and SIM information, and provides traffic limit control.

> **Note:** Whilst running ModemManager, [gammu](https://archlinux.org/packages/?name=gammu) will not work.

#### NetworkManager

[NetworkManager](NetworkManager.md) uses [ModemManager](Mobile_broadband_modem.md#modemmanager) to work with mobile broadband modems. See [NetworkManager#Mobile broadband support](NetworkManager/installation.md#mobile-broadband-support).

#### systemd-networkd

[systemd-networkd](Systemd-networkd.md) uses [ModemManager](Mobile_broadband_modem.md#modemmanager) to work with mobile broadband modems. See [systemd.network(5) § \[MOBILENETWORK\] SECTION OPTIONS](https://man.archlinux.org/man/systemd.network.5#%5BMOBILENETWORK%5D_SECTION_OPTIONS) and [systemd-networkd#WWAN connection using DHCP](Systemd-networkd.md#wwan-connection-using-dhcp).

#### libmbim

Install [libmbim](https://archlinux.org/packages/?name=libmbim). To bring up the modem you can use `mbim-network` which is a wrapper for `mbimcli` calls. First create a profile for mbim-network.

`/etc/mbim-network.conf`
```
APN=apn=internet.myisp.example
```

Now connect to the network with:

```
# mbim-network /dev/cdc-wdmX start
```

Then follow [Network configuration](Network_configuration.md) to bring up the `ww*` interface and get an IP address using DHCP.

#### pppd

[pppd](Ppp.md) can be used to configure mobile connections. Step by step instruction is available on [ppp/Mobile broadband modem](Ppp/Mobile_broadband_modem.md). Optionally, [pppconfig](https://aur.archlinux.org/packages/pppconfig/) (AUR) can be used to simplify the pppd configuration using dialog interface.

#### wvdial

See main article: [wvdial](Wvdial.md)

#### netctl

Netctl can be used to establish a connection using a USB modem. An example configuration file provided by [netctl](https://archlinux.org/packages/?name=netctl) is located at `/etc/netctl/examples/mobile_ppp`. Minimally you will probably have to specify

`/etc/netctl/mobile_ppp`
```
Interface=cdc-wdmX
Connection=mobile_ppp
AccessPointName=apn=internet.myisp.example
```

See the [netctl](Netctl.md) article and [netctl.profile(5)](https://man.archlinux.org/man/netctl.profile.5) for more information.

## Tips and tricks

### Disable mode switching

Some ways to disable [usb_modeswitch](https://archlinux.org/packages/?name=usb_modeswitch) from operating on a device before the device was inserted, for example to be able to read the initial flash memory (ZeroCD), are:

#### By the configuration file

`/etc/usb_modeswitch.conf`
```
DisableSwitching=1
```

#### With a udev rule

Masking the udev rule the package is using can be achieved with

```
# ln -s /dev/null /etc/udev/rules.d/40-usb_modeswitch.rules
```

### AT commands

> **This article or section is out of date.** **Reason:** Only mentions 2G and 3G, both are being phased out or have already been worldwide. (Discuss in [Talk:Mobile broadband modem](https://wiki.archlinux.org/title/Talk:Mobile_broadband_modem))

> **This article or section needs expansion.** **Reason:** Are there equivalents for 4G and 5G commands? (Discuss in [Talk:Mobile broadband modem](https://wiki.archlinux.org/title/Talk:Mobile_broadband_modem))

There are some useful commands:

- `AT^U2DIAG=0` - the device is only Modem
- `AT^U2DIAG=1` - device is in modem mode + CD ROM
- `AT^U2DIAG=255` - the device in modem mode + CD ROM + Card Reader
- `AT^U2DIAG=256` - the device in modem mode + Card Reader
- `AT+CPIN=PIN-CODE` - enter PIN-code
- `AT+CUSD=1,PDU-encoded-USSD-code,15` - USSD request, result can be found (probably) in `/dev/ttyUSB2`.

Encode `*100#` to PDU format:

```
$ perl -e '@a=split(//,unpack("b*","*100#")); for ($i=7; $i < $#a; $i+=8) { $a[$i]="" } print uc(unpack("H*", pack("b*", join("", @a))))."\n"'
```

Decode `AA180C3602` from PDU format:

```
$ perl -e '@a=split(//,unpack("b*", pack("H*","AA180C3602"))); for ($i=6; $i < $#a; $i+=7) {$a[$i].="0" } print pack("b*", join("", @a)).""'
```

Answer decoding (this example is balance response: `151.25`):

```
$ perl -e 'print pack("H*", "003100350031002C003200350020044004430431002E0020");'
```

Some operators return USSD result in PDU encoding, so you should check proper decoding method.

- `AT+CSQ` - get signal quality (`AT+CSQ=?`)
- `AT+GMI` - get manufacturer
- `AT+GMM` - get model
- `AT+GMR` - get revision
- `AT+GMN` - get IMEI
- `AT+COPS?` - get operator info
- `AT^CARDLOCK="NCK-code"` - unlock modem. NCK-code should be calculated by IMEI. After that modem can work with any GSM-provider.
- `AT^SYSCFG=mode, order, band, roaming, domain` - System Config

Mode:

- `2` Automatic search
- `13` 2G ONLY
- `14` 3G ONLY
- `16` No change

Order:

- `0` Automatic search
- `1` 2G first, then 3G
- `2` 3G first, then 2G
- `3` No change

Band:

- `80` GSM DCS systems
- `100` Extended GSM 900
- `200` Primary GSM 900
- `200000` GSM PCS
- `400000` WCDMA IMT 2000
- `3FFFFFFF` Any band
- `40000000` No change of band

Roaming:

- `0` Not supported
- `1` Roaming is supported
- `2` No change

Domain:

- `0` CS_ONLY
- `1` PS_ONLY
- `2` CS_PS
- `3` ANY
- `4` No change

### Monitor used bandwidth

Frequently a mobile connection obtained via a mobile phone operator comes with restricted bandwidth, so that you are only allowed to use a certain bandwidth per time (e.g. 1GB per month). While it is quite straight-forward to know which type of network applications are pretty bandwidth extensive (e.g. video streaming, gaming, torrent, etc.), it may be difficult to keep an overview about overall consumed bandwidth.

A number of tools are available to help with that. Two console tools are [vnstat](https://archlinux.org/packages/?name=vnstat), which allows to keep track of bandwith over time, and [iftop](https://archlinux.org/packages/?name=iftop) to monitor bandwidth of individual sessions.

The internal web server found in some devices, such as some Huawei HiLink, might also show information about bandwidth usage.

### Reading SMS

#### With dedicated software

Install [gnokii](https://aur.archlinux.org/packages/gnokii/) (AUR), then:

```
$ mkdir -p $XDG_CONFIG_HOME/gnokii
```

Usually the configuration directory is `~/.config/gnokii`.

```
$ cp /etc/gnokiirc ~/.config/gnokii/config
```

Edit `~/.config/gnokii/config` as follows:

```
port = /dev/ttyUSB0
```

You may have to use a different port depending on your configuration, for example `/dev/ttyUSB1` or something else:

```
model = AT
connection = serial
```

You need to be part of the `uucp` [group](Users_and_groups.md#group-management) to use `/dev/ttyUSB0`.

Then launch gnokii:

```
$ xgnokii
```

Click on the "SMS" icon button, a window opens up. Then click: "messages->activate sms reading". Your messages will show up in the window.

**Command line script**:

A small command line script using gnokii to read SMS on your SIM card (not phone memory) without having to start a GUI:

```
$ gnokii --getsms SM 0 end 2>&1|grep Text -A1 -B3|grep -v Text
```

What it does:

```
gnokii # invoke gnokii
--getsms SM 0 end # read SMS from SM-memory location (=SIM card) starting at 0 and reading all occupied memory locations ("end")
2>&1 # connect STDERR to STDOUT to make sure the output from the --getsms command can be piped to grep
|grep Text # pipe output from gnokii to grep, anchoring at output containing "Text"
-A1 -B3 # print one line after the matched pattern and three lines before the matched pattern
|grep -v Text # grep result to another grep to exclude the "Text" line (-v for inverting the pattern)
```

Granted this does not work very well if your SMS contains the word "Text", but you may adapt the script to your liking.

Another option is to use `mmcli`, you can use simple bash script like [this one](https://github.com/kamzone/3msg) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-10-12—HTTP 404\] that is also used to write messages or this one below:

```
#!/bin/sh
#get modem number
MODEMNO=$(mmcli -L | grep -o "Modem/[0-9]" | grep -o [0-9]$)
#list all SMS messages, and select this with highest id (usually newest one)
SMSNO=$(mmcli -m ${MODEMNO} --messaging-list-sms | awk '/received/{split($1, ar, /\//); print ar[6]; exit}')
#read message with highest id
mmcli -m ${MODEMNO} -s ${SMSNO}
```

#### With email like web interface

Some Devices, such as some Huawei HiLink, include an email like web interface for SMS. It is included in the device internal web server, which is used for other purposes too.

### Writing SMS

```
#!/bin/sh
#get modem number
MODEMNO=$(mmcli -L | grep -o "Modem/[0-9]" | grep -o [0-9]$)
#create sms in modem and get number
SMSNO=$(mmcli -m ${MODEMNO} --messaging-create-sms="text='$1',number=+$2" |  grep -o [0-9]*$)
#send message
mmcli -s ${SMSNO} --send
# delete all sent messages
for i in $(mmcli -m ${MODEMNO} --messaging-list-sms | grep " (sent)" | cut -f5 -d' ') ; do
    mmcli -m ${MODEMNO} --messaging-delete-sms=$i
done
```

You may need give permission by creating file with content like

`/etc/polkit-1/rules.d/49-nopasswd_mmcli.rules`
```
polkit.addRule(function(action, subject) {
    if (action.id == "org.freedesktop.ModemManager1.Messaging" &&
        subject.isInGroup("uucp"))
    {
        return polkit.Result.YES;
    }
});
```

### Commands to restart the device

Unplugging, and plugging, the device is sometimes used to restart the USB device. The following describes how to do that from the shell. Doing that from the shell might be useful, if, for example, the plug is at the rear side of the PC. The method described is not just for USB modems. It should be good for many other USB devices.

The important part is that the requirements are for the USB bus, and the port, the device is attached to. There could be one, or more, sub ports too. Suppose I obtained bus 2 and port 4, without sub ports, for my device from the output of `lsusb -t`. This information is also recorded in the journal. With

```
$ cat /sys/bus/usb/drivers/usb/2-4/product
```

I can verify it is the intended device.

The following sequence will restart the device:

```
# echo 2-4 > /sys/bus/usb/drivers/usb/unbind
# sleep 10
# echo 2-4 > /sys/bus/usb/drivers/usb/bind
```

Some more comments are at, for example, <https://askubuntu.com/questions/1036341/unplug-and-plug-in-again-a-usb-device-in-the-terminal>.

## Troubleshooting

### Connection halts after few minutes running

This problem commonly occurs on some modems which locked by a mobile operator. You can successfully connect to the internet but after few minutes connection halts and your modem reboots. That happens because an operator built a some checks into modem firmware so a modem checks if a branded software is running on your pc, but usually that software is Windows-only, and obviously you do not use it. Fix (it works on ZTE-mf190 at least) is simple - send this command through serial port (use minicom or similar soft):

```
AT+ZCDRUN=E\r\n
```

This command will delete a `NODOWNLOAD.FLG` file in the modem's filesystem - it will disable such checks.

Another possibility for such disconnections is to help the customer save bandwidth, which might be expensive. With Huawei HiLink devices with a web interface, there might be an option there to set a longer period of inactivity before the connection hangs up.

### Low connection speed

Someone claims that the connection speed under Linux is lower than Windows [\[3\]](https://bbs.archlinux.org/viewtopic.php?id=111513). This is a short summary for possible solutions which are not fully verified.

In most of conditions, the low speed is caused by bad receiver signals and too many people in cell. But you still could use the following method to try to improve the connection speed:

- QoS parameter can be set with the `AT+CGEQMIN` and `AT+CGEQREQ` commands. It should also be possible to decrease and limit the connection speed. Add the following `Init` command in `/etc/wvdial.conf`:

```
Init6 = AT+CGEQMIN=1,4,64,640,64,640
Init7 = AT+CGEQREQ=1,4,64,640,64,640
```

- Baud parameter in `/etc/wvdial.conf` could be used to increase the connection speed:

```
Baud = 460800
```

It is advisable to see the baud rate set by the official modem application for Windows (possibly `9600` on Vista).

### Fix image quality

If you are getting low quality images while browsing the web over a mobile broadband connection with the hints `shift+r improves the quality of this image` and `shift+a improves the quality of all images on this page`, follow these instructions:

[Install](Help/Reading.md#installation-of-packages) [tinyproxy](https://archlinux.org/packages/?name=tinyproxy).

Edit `/etc/tinyproxy/tinyproxy.conf` and insert the following two lines:

```
AddHeader "Pragma" "No-Cache"
AddHeader "Cache-Control" "No-Cache"
```

[Start](Help/Reading.md#control-of-systemd-units) `tinyproxy.service`

Configure your browser to use `localhost:8888` as a [proxy server](Proxy_server.md) and you are all done. This is especially useful if you are using, for example, Google [Chrome](Chromium.md) which, unlike Firefox, does not allow you to modify the Pragma and Cache-Control headers.

### ModemManager does not recognize the modem

In case ModemManager does not recognize the modem, check the [unit status](Help/Reading.md#control-of-systemd-units) of `ModemManager.service`. If you get error messages such as `Couldn't check support for device` and `not supported by any plugin`, you may have to whitelist your device using the [ModemManager filter rules](https://www.freedesktop.org/software/ModemManager/api/latest/ref-overview-modem-filter.html).

### FCC locking

The FCC lock is a software lock integrated in WWAN modules shipped by several different laptop manufacturers like Lenovo, Dell, or HP. This lock prevents the WWAN module from being put online until some specific unlock procedure (usually a magic command sent to the module) is performed.

Since release 1.18.4, the ModemManager daemon no longer automatically performs the FCC unlock procedure [\[4\]](https://gitlab.freedesktop.org/mobile-broadband/ModemManager/-/issues/402#note_1153490).

ModemManager will keep on providing support for the known FCC unlock procedures, but [no longer automatically](https://gitlab.freedesktop.org/mobile-broadband/ModemManager/-/merge_requests/685): the user must install and select the FCC unlock procedure needed in the specific laptop being used. This applies to: EM7355, MC8805, MC7355, EM7455, SDX55, EM120.

The [modemmanager](https://archlinux.org/packages/?name=modemmanager) package ships several scripts installed under `/usr/share/ModemManager/fcc-unlock.available.d/` and named as `vid:pid` with either the PCI or USB vendor and product IDs. However, they are not used if they are not in the `/etc/ModemManager` directory.

For each device the `vid:pid` can be found in the brackets at the end of the line:

```
# lspci -nn
```

To enable unlock script for the device it must be symlinked like so:

```
# ln -sft /etc/ModemManager/fcc-unlock.d /usr/share/ModemManager/fcc-unlock.available.d/vid:pid
```

For a Quectel EM120 modem that would be:

```
# ln -sft /etc/ModemManager/fcc-unlock.d /usr/share/ModemManager/fcc-unlock.available.d/1eac:1001
```

See the [ModemManager documentation](https://modemmanager.org/docs/modemmanager/fcc-unlock/) for more information.

### NetworkManager: Device not available / rfkill block

If NetworkManager persists on that the device (e.g. */dev/cdc-wdm0*) is not available while ModemManager can use it, it could either be, that the device is blocked using a hardware switch, by [rfkill](Network_configuration/Wireless/tips-and-tricks.md#rfkill-caveat) or just NetworkManager believes that.

Check *rfkill* with:

```
# rfkill
ID TYPE      DEVICE                   SOFT      HARD
 0 bluetooth tpacpi_bluetooth_sw unblocked unblocked
 1 wwan      tpacpi_wwan_sw      unblocked unblocked
 2 wlan      phy0                unblocked unblocked
 8 bluetooth hci0                unblocked unblocked
```

The *wwan* device should be listed as unblocked for both SOFT & HARD. If it is HARD blocked, a hardware switch blocks the device. If it is SOFT blocked, unblock it using:

```
# rfkill unblock wwan
```

If NetworkManager still declares the device not available, it could be that NetworkManager is not synced with *rfkill*. Check that using:

```
$ nmcli radio
WIFI-HW  WIFI     WWAN-HW  WWAN
enabled  enabled  enabled  enabled
```

If WWAN is listed as disabled, enable it using:

```
$ nmcli radio wwan on
```

### ModemManager connects successfully but the interface does not show any IP address

This has been reported to happen on some LTE modems with buggy or incompatible firmware versions. In this scenario, when inspecting the bearer with:

```
$ mmcli -m [your modem index] -b 1
```

It can be seen how the **IPv4 configuration** section shows no IP address, and may show `dhcp` as the `method` despite the associated interface (e.g. `wwan0`) not being dhcp-capable. In this cases, the modem firmware is not behaving correctly and it should be upgraded.

### Sending USSD requests fail with "NetworkTimeout"

Sending USSD requests may fail with such error:

```
ModemManager[3366163]: <dbg> [1791879344.964515] [modem0] network reported USSD message: Network timeout
```

Your carrier may not support VoLTE and before sending USSD request you need to change network mode to 2G/3G:

```
$ mmcli -m [your modem index] --set-allowed-modes=2G
```

Change back to 4G:

```
$ mmcli -m [your modem index] --set-allowed-modes=4G
```

## See also

- [Wikipedia:Mobile broadband modem](https://en.wikipedia.org/wiki/Mobile_broadband_modem)
- [Wikipedia:Wireless WAN](https://en.wikipedia.org/wiki/Wireless_WAN)
- [Wikipedia:Mobile broadband](https://en.wikipedia.org/wiki/Mobile_broadband)
