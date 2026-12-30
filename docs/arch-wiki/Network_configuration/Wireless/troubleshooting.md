---
title: "Network configuration/Wireless: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration/Wireless#Troubleshooting"
license: "GFDL-1.3-or-later"
aliases: ["Wi-Fi", "Wireless", "Wireless network configuration"]
categories: ["Wireless networking", "Network configuration"]
revision: 886317
updated: "2026-09-27"
part_of: "Network_configuration/Wireless.md"
---

# Network configuration/Wireless: Troubleshooting

This section contains general troubleshooting tips, not strictly related to problems with drivers or firmware. For such topics, see next section [#Troubleshooting drivers and firmware](troubleshooting-drivers-and-firmware.md).

## Temporary internet access

If you have problematic hardware and need internet access to, for example, download some software or get help in forums, you can make use of Android's built-in feature for internet sharing via USB cable. See [Android tethering#USB tethering](../../Android_tethering.md#usb-tethering) for more information.

## Observing logs

A good first measure to troubleshoot is to analyze the system's logfiles first. In order not to manually parse through them all, it can help to open a second terminal/console window and watch the kernels messages with

```
# dmesg -w
```

while performing the action, e.g. the wireless association attempt.

When using a tool for network management, the same can be done for systemd with

```
# journalctl -f 
```

Frequently, a wireless error is accompanied by a deauthentication with a particular reason code, for example:

```
wlan0: deauthenticating from XX:XX:XX:XX:XX:XX by local choice (reason=3)
```

Looking up [the reason code](http://www.aboutcher.co.uk/2012/07/linux-wifi-deauthenticated-reason-codes/) might give a first hint. Maybe it also helps you to look at the control message [flowchart](https://wireless.wiki.kernel.org/en/developers/documentation/mac80211/auth-assoc-deauth), the journal messages will follow it.

The individual tools used in this article further provide options for more detailed debugging output, which can be used in a second step of the analysis, if required.

## Failed to get IP address

> **This article or section is out of date.** **Reason:** *iwconfig* is deprecated, see [#iw and wireless tools comparison](utilities.md#iw-and-wireless_tools-comparison) (Discuss in [talk:Network_configuration/Wireless#wireless_tools](https://wiki.archlinux.org/title/Talk:Network_configuration/Wireless#wireless_tools))

- If you can get an IP address for a wired interface and not for a wireless interface, try disabling the wireless card's [power saving](tips-and-tricks.md#power-saving) features (specify `off` instead of `on`).

- If you get a timeout error due to a *waiting for carrier* problem, then you might have to set the channel mode to `auto` for the specific device:

```
# iwconfig wlan0 channel auto
```

Before changing the channel to auto, make sure your wireless interface is down. After it has successfully changed it, you can bring the interface up again and continue from there.

## Valid IP address but cannot resolve host

If you are on a public wireless network that may have a [captive portal](https://en.wikipedia.org/wiki/Captive_portal), make sure to query an HTTP page (not an HTTPS page) from your web browser, as some captive portals only redirect HTTP. If this is not the issue, [check if you can resolve domain names](../../Domain_name_resolution.md#resolve-a-domain-name-using-nss), it may be necessary to use the DNS server advertised via DHCP.

## Setting RTS and fragmentation thresholds

Wireless hardware disables RTS and fragmentation by default. These are two different methods of increasing throughput at the expense of bandwidth (i.e. reliability at the expense of speed). These are useful in environments with wireless noise or many adjacent access points, which may create interference leading to timeouts or failing connections.

Packet fragmentation improves throughput by splitting up packets with size exceeding the fragmentation threshold. The maximum value (2346) effectively disables fragmentation since no packet can exceed it. The minimum value (256) maximizes throughput, but may carry a significant bandwidth cost.

```
# iw phy0 set frag 512
```

[RTS](https://en.wikipedia.org/wiki/IEEE_802.11_RTS/CTS) improves throughput by performing a handshake with the access point before transmitting packets with size exceeding the RTS threshold. The maximum threshold (2347) effectively disables RTS since no packet can exceed it. The minimum threshold (0) enables RTS for all packets, which is probably excessive for most situations.

```
# iw phy0 set rts 500
```

> **Note:** `phy0` is the name of the wireless device as listed by `iw phy`.

## Random disconnections

### Cause #1

If your [journal](../../Systemd/Journal.md) says `wlan0: deauthenticating from MAC by local choice (reason=3)` and you lose your Wi-Fi connection, it is likely that you have a bit too aggressive power-saving on your Wi-Fi card. Try disabling the wireless card's [power saving](../../Power_management.md#network-interfaces) features (specify `off` instead of `on`).

If your card does not support enabling/disabling power save mode, check the BIOS for power management options. Disabling PCI-Express power management in the BIOS of a Lenovo W520 resolved this issue.

### Cause #2

If you are experiencing frequent disconnections and your [journal](../../Systemd/Journal.md) shows messages such as

`ieee80211 phy0: wlan0: No probe response from AP xx:xx:xx:xx:xx:xx after 500ms, disconnecting`

try changing the channel bandwidth to `20MHz` through your router's settings page.

### Cause #3

On some laptop models with hardware rfkill switches (e.g., Thinkpad X200 series), due to wear or bad design, the switch (or its connection to the mainboard) might become loose over time resulting in seemingly random hardblocks/disconnects when you accidentally touch the switch or move the laptop. There is no software solution to this, unless your switch is electrical and the BIOS offers the option to disable the switch. If your switch is mechanical (and most are), there are lots of possible solutions, most of which aim to disable the switch: Soldering the contact point on the mainboard or Wi-Fi card, gluing or blocking the switch, using a screw nut to tighten the switch or removing it altogether.

### Cause #4

Another cause for frequent disconnects or a complete failure to connect may also be a sub-standard router, incomplete settings of the router, interference by other wireless devices or low quality signal.

To troubleshoot, first try to connect to the router with no authentication and by getting closer to it. If it does not work, reboot the router and try with another device first.

If that works, enable WPA/WPA2 again but choose fixed and/or limited router settings. For example:

- If the router is considerably older than the wireless device you use for the client, test if it works with setting the router to one wireless mode.
- Disable mixed-mode authentication (e.g. only WPA2 with AES, or TKIP if the router is old).
- Try a fixed/free channel rather than "auto" channel (maybe the router next door is old and interfering).
- Disable [WPS](https://en.wikipedia.org/wiki/Wi-Fi_Protected_Setup).
- Change the router's 5 GHz channel(s) to a [non-DFS (Dynamic Frequency Selection) channel](https://en.wikipedia.org/wiki/List_of_WLAN_channels#5_GHz_.28802.11a.2Fh.2Fj.2Fn.2Fac.2Fax.29). Connections on such channels [may be dropped or suddenly switched](https://wifinigel.blogspot.com/2018/05/the-5ghz-problem-for-wi-fi-networks-dfs.html) due to interference from nearby weather radar.
- Try setting your client to 2.4 GHz only instead of letting it choose what it thinks is best between 5 GHz and 2.4 GHz (the later has a lower throughput but will provide a more stable connection over longer distances).
- Disable `40MHz` channel bandwidth (lower throughput but less likely collisions) with `cfg80211.cfg80211_disable_40mhz_24ghz=1`.
- If the router has quality of service settings, check completeness of settings (e.g. Wi-Fi Multimedia (WMM) is part of optional QoS flow control. An erroneous router firmware may advertise its existence although the setting is not enabled).

### Cause #5

On some wireless network adapters (e.g. Qualcomm Atheros AR9485), random disconnects can happen with a DMA error:

`# journalctl -xb`
```
ath: phy0: DMA failed to stop in 10 ms AR_CR=0x00000024 AR_DIAG_SW=0x02000020 DMADBG_7=0x0000a400
wlp1s0: authenticate with 56:e7:ee:7b:55:bc
wlp1s0: send auth to 56:e7:ee:7b:55:bc (try 1/3)
wlp1s0: send auth to 56:e7:ee:7b:55:bc (try 2/3)
wlp1s0: send auth to 56:e7:ee:7b:55:bc (try 3/3)
wlp1s0: authentication with 56:e7:ee:7b:55:bc timed out
```

A possible workaround is to disable the [Intel IOMMU driver (DMA)](https://docs.kernel.org/arch/x86/iommu.html), adding `intel_iommu=off` to the [kernel parameters](../../Kernel_parameters.md) [\[4\]](https://bbs.archlinux.org/viewtopic.php?pid=1907446#p1907446).

> **Note:** The Intel IOMMU driver is needed for some advanced virtual machine features, like PCI pass-through.

### Cause #6

If you are using a device with `iwlwifi` and `iwlmvm` for wireless connectivity, and your Wi-Fi card appears to disappear when on battery power (perhaps after a reboot or resuming from suspend), this can be fixed by configuring power saving settings in iwlmvm.

Create the file `/etc/modprobe.d/iwlmvm.conf` if it does not exist already, then add the following line to it:

`/etc/modprobe.d/iwlmvm.conf`
```
options iwlmvm power_scheme=1
```

A `power_scheme` of 1 sets iwlmvm to "Always Active." Available options are:

| Value | Description |
|---|---|
| 1 | Always Active |
| 2 | Balanced |
| 3 | Low-power |

This fix was discovered at [\[5\]](https://forums.debian.net/viewtopic.php?t=121696#p576208).

### Cause #7

If your device undergoes long periods of inactivity (e.g. a file server), the disconnection may be due to power saving, which will block incoming traffic and prevent connections. Try disabling power saving for the interface:

```
# iw dev interface set power_save off
```

You can create a udev rule to do this on boot, see [Power management#Network interfaces](../../Power_management.md#network-interfaces).

### Cause #8

If you notice occasional interruptions when connected to a mesh network (e.g., Wi-Fi 6) and notice a message such as:

`# journalctl -b`
```
kernel: wlan0: disconnect from AP aa:bb:cc:dd:ee:ff for new auth to 11:22:33:44:55:66
```

You are experiencing roaming issues. Depending on your mean of connection and the issue at hand, one could:

- Lock the BSSID (the `aa:bb:cc:dd:ee:ff` show above) in NetworkManager if roaming is not desired (see [NetworkManager#Regular network disconnects, latency and lost packets (Wi-Fi)](../../NetworkManager/troubleshooting.md#regular-network-disconnects-latency-and-lost-packets-wi-fi)).
- Adjust the `bgscan` setting in [Wpa_supplicant#Roaming](../../Wpa_supplicant.md#roaming)

## Wi-Fi networks invisible because of incorrect regulatory domain

If the computer's Wi-Fi channels do not match those of the user's country, some in-range Wi-Fi networks might be invisible because they use wireless channels that are not allowed by default. The solution is to configure the regulatory domain correctly; see [#Respecting the regulatory domain](tips-and-tricks.md#respecting-the-regulatory-domain).

## Unable to connect to visible European wireless networks

WLAN adapters are shipped with a default regulatory domain. If your access point does not operate within these limitations, you will not be able to connect to the network. See [#Respecting the regulatory domain](tips-and-tricks.md#respecting-the-regulatory-domain).
