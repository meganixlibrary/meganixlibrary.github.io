---
title: "Network configuration/Wireless: iw"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration/Wireless#iw"
license: "GFDL-1.3-or-later"
aliases: ["Wi-Fi", "Wireless", "Wireless network configuration"]
categories: ["Wireless networking", "Network configuration"]
revision: 886317
updated: "2026-09-27"
part_of: "Network_configuration/Wireless.md"
---

# Network configuration/Wireless: iw

> **Note:**
> - Note that most of the commands have to be executed with [root permissions](../../Users_and_groups.md). Executed with normal user rights, some of the commands (e.g. *iw list*) will exit without error but not produce the correct output either, which can be confusing.
> - Depending on your hardware and encryption type, some of these steps may not be necessary. Some cards are known to require interface activation and/or access point scanning before being associated to an access point and being given an IP address. Some experimentation may be required. For instance, WPA/WPA2 users may try to directly activate their wireless network from step [#Connect to an access point](iw.md#connect-to-an-access-point).

Examples in this section assume that your wireless device interface is `interface` and that you are connecting to `your_essid` Wi-Fi access point. Replace both accordingly.

## Get the name of the interface

> **Tip:** See [official documentation](https://wireless.wiki.kernel.org/en/users/documentation/iw) of the *iw* tool for more examples.

To get the name of your wireless interface, do:

```
$ iw dev
```

The name of the interface will be output after the word "Interface". For example, it is commonly `wlan0`.

## Get the status of the interface

To check link status, use the following command.

```
$ iw dev interface link
```

You can get statistic information, such as the amount of tx/rx bytes, signal strength etc., with the following command:

```
$ iw dev interface station dump
```

## Activate the interface

> **Tip:** Usually this step is not required.

Some cards require that the kernel interface be activated before you can use *iw* or *wireless_tools*:

```
# ip link set interface up
```

> **Note:** If you get errors like `RTNETLINK answers: Operation not possible due to RF-kill`, make sure that hardware switch is *on*. See [#Rfkill caveat](tips-and-tricks.md#rfkill-caveat) for details.

To verify that the interface is up, inspect the output of the following command:

`$ ip link show interface`
```
3: wlan0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc mq state DOWN mode DORMANT group default qlen 1000
    link/ether 12:34:56:78:9a:bc brd ff:ff:ff:ff:ff:ff
```

The `UP` in `<BROADCAST,MULTICAST,UP,LOWER_UP>` is what indicates the interface is up, not the later `state DOWN`.

## Discover access points

To see what access points are available:

```
# iw dev interface scan | less
```

> **Note:** If it displays `Interface does not support scanning`, then you probably forgot to install the firmware. In some cases, this message is also displayed when not running *iw* as root.

> **Tip:** Depending on your location, you might need to set the correct [regulatory domain](tips-and-tricks.md#respecting-the-regulatory-domain) in order to see all available networks.

The important points to check:

- **SSID:** the name of the network.
- **Signal:** is reported in a wireless power ratio in dBm (e.g. from -100 to 0). The closer the negative value gets to zero, the better the signal. Observing the reported power on a good quality link and a bad one should give an idea about the individual range.
- **Security:** it is not reported directly, check the line starting with `capability`. If there is `Privacy`, for example `capability: ESS Privacy ShortSlotTime (0x0411)`, then the network is protected somehow.
  - If you see an `RSN` information block, then the network is protected by [Robust Security Network](https://en.wikipedia.org/wiki/IEEE_802.11i-2004) protocol, also known as WPA2.
  - If you see an `WPA` information block, then the network is protected by [Wi-Fi Protected Access](https://en.wikipedia.org/wiki/Wi-Fi_Protected_Access) protocol.
  - In the `RSN` and `WPA` blocks, you may find the following information:
    - **Group cipher:** value in TKIP, CCMP, both, others.
    - **Pairwise ciphers:** value in TKIP, CCMP, both, others. Not necessarily the same value than Group cipher.
    - **Authentication suites:** value in PSK, 802.1x, others. For home router, you will usually find PSK (*i.e.* passphrase). In universities, you are more likely to find 802.1x suite which requires login and password. Then you will need to know which key management is in use (e.g. EAP), and what encapsulation it uses (e.g. PEAP). See [#WPA2 Enterprise](authentication.md#wpa2-enterprise) and [Wikipedia:Authentication protocol](https://en.wikipedia.org/wiki/Authentication_protocol) for details.
  - If you see neither `RSN` nor `WPA` blocks but there is `Privacy`, then WEP is used.

## Set operating mode

You might need to set the proper operating mode of the wireless card. More specifically, if you are going to connect an [ad-hoc network](../../Ad-hoc_networking.md), you need to set the operating mode to `ibss`:

```
# iw dev interface set type ibss
```

> **Note:** Changing the operating mode on some cards might require the wireless interface to be *down* (`ip link set interface down`).

> **Note:** During changing of the operating mode to AP (`iw interface set type ap`) you will get an error like this:
> ```
> You need to run a management daemon, e.g. hostapd,
> see https://wireless.wiki.kernel.org/en/users/documentation/hostapd
> for more information on how to do that.
> ```
>
> This can be bypassed by changing the operating mode to `__ap` (`iw interface set type __ap`). [\[1\]](https://git.kernel.org/pub/scm/linux/kernel/git/jberg/iw.git/tree/interface.c#n179)

## Connect to an access point

Depending on the encryption, you need to associate your wireless device with the access point to use and pass the encryption key:

- **No encryption**
  ```
  # iw dev interface connect "your_essid"
  ```
- **WEP**
  - using a hexadecimal or ASCII key (the format is distinguished automatically, because a WEP key has a fixed length):
    ```
    # iw dev interface connect "your_essid" key 0:your_key
    ```
  - using a hexadecimal or ASCII key, specifying the third set up key as default (keys are counted from zero, four are possible):
    ```
    # iw dev interface connect "your_essid" key d:2:your_key
    ```
- **Other**
  - *iw* can only handle WEP. To connect using other encryption schemes, see the section on [#Authentication](authentication.md) below.

Regardless of the method used, you can check if you have associated successfully:

```
# iw dev interface link
```
