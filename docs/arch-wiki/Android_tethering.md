---
title: "Android tethering"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Android_tethering"
license: "GFDL-1.3-or-later"
categories: ["Android", "Network sharing"]
revision: 872675
updated: "2026-05-01"
---

# Android tethering

**Related articles**

- [Android](Android.md)

[Tethering](https://en.wikipedia.org/wiki/Tethering) is a way to have internet access on your PC through your smartphone using its network connection. USB tethering and Wi-Fi access point tethering are natively supported. USB [reverse tethering](Android_tethering.md#reverse-tethering)—to have internet access on your smartphone through your PC—is also possible.

## Natively

### USB tethering

> **This article or section needs expansion.** **Reason:** Should have a new section for RNDIS networking, which mostly just works. (Discuss in [Talk:Android tethering](https://wiki.archlinux.org/title/Talk:Android_tethering))

USB tethering is available since Android 2.2 "Froyo" and usually provides a more reliable connection than Wi-Fi while being faster than Bluetooth. Since USB tethering is a wired method, it also consumes less power than wireless methods for a comparable connectivity quality.

- Connect the phone to your computer via USB (the USB connection mode -- Phone Portal, Memory Card or Charge only -- is not important, but please note that you will not be able to change the USB mode during tethering)
- Enable the tethering option from your phone. This is usually done from one of:
  - *Settings > Wireless & networks > Internet tethering* (or *Tethering & portable hotspot*, for more recent versions)
  - *Settings > More... > Tethering & mobile hotspot > USB tethering*
- Install the [usb_modeswitch](https://archlinux.org/packages/?name=usb_modeswitch) package. See [Mobile broadband modem#Mode switching](Mobile_broadband_modem.md#mode-switching) for more information.
- Follow [Network configuration](Network_configuration.md).

> **Note:** The network interface name may change depending on the USB port you use. You may want to [change the interface name](Network_configuration.md#change-interface-name) to create a unique name for your device regardless of the USB port.

If you are using a cellular data plan and you have recently entered a new billing period, you may need to restart your phone.

#### Using systemd-networkd with udev

Using [systemd-networkd](Systemd-networkd.md) you can automatically adjust the networking to use the phone as the gateway when plugged in.

`/etc/udev/rules.d/90-android-tethering.rules`
```
# Execute pairing program when appropriate
ACTION=="add|remove", SUBSYSTEM=="net", ATTR{idVendor}=="18d1", ENV{ID_USB_DRIVER}=="rndis_host", SYMLINK+="android"
```

You may have to adjust the `idVendor` attribute depending on your phone. You can check using *udevadm*:

```
$ udevadm info /sys/class/net/enp0s26u1u2
```

Then create the corresponding systemd-networkd file:

`/etc/systemd/network/50-enp0s26u1u2.network`
```
[Match]
Name=enp0s26u1u2

[Network]
DHCP=yes
```

### Wi-Fi access point

Using an Android phone as a Wi-Fi access point (to a 3G/4G mobile internet connection) is available for devices running Android 2.2 "Froyo" or newer.

Enable it via one of the following:

- *Settings > Wireless & networks > Internet tethering > Wi-Fi access point*
- *Settings > More... > Tethering & mobile hotspot > Mobile Wi-Fi hotspot*

> **Note:**
> - On some phones, this method will discharge the battery rapidly and tends to cause intense heating, unlike USB.
> - On some phones, it is only possible to tether the mobile data and not "bridge" the Wi-Fi Signal.

### Tethering via Bluetooth

Android (from at least 4.0 onwards, possibly earlier) can provide a Bluetooth personal-area network (PAN) in access point mode.

NetworkManager can perform this action and handle the network initialisation itself; consult its documentation for more details.

Alternatively: pair and ensure you can connect your computer and Android device, as described on [Bluetooth](Bluetooth.md), then, substituting the address of the Android device (here given as `AA_BB_CC_DD_EE_FF`), do:

```
$ dbus-send --system --type=method_call --dest=org.bluez /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF org.bluez.Network1.Connect string:'nap'
```

This will create a network interface `bnep0`. Finally, [configure a network connection](Network_configuration.md) on this interface; Android offers DHCP by default.

## USB tethering via Android apps

Many cell carriers treat hotspot data independently from the data used by the phone itself. Unless one is subscribed to a data plan that includes hotspot data, native Android tethering may not be available or will be throttled to impractically slow speeds. Some apps have been created to work around this problem.

### Tetrd

Tetrd is a newer USB tethering app for Android featuring bidirectional tethering and functions without USB debugging or requiring root privileges to run on Linux. Like EasyTether, it requires payment to use its full functionality.

Get the [Tetrd](https://tetrd.app/server) Linux server software and install it via:

```
# pacman -U tetrd.linux_amd64.pkg.tar.xz
```

Once installed, Tetrd should be accessible from the applications menu of your desktop environment. Make sure the Tetrd android app is installed on your phone. Then, open Tetrd on your PC and connect your phone. When connected, Tetrd should appear automatically, prompting the user to run in either normal or reverse tethering modes.

## Reverse tethering

Reverse tethering is to provide internet connection to Android through PC. [gnirehtet](https://aur.archlinux.org/packages/gnirehtet/) (AUR) and Tetrd provide reverse tethering.

Connect your phone to your computer via USB like mentioned above and start:

```
$ gnirehtet run
```

> **Note:** [gnirehtet](https://aur.archlinux.org/packages/gnirehtet/) (AUR) currently only supports USB.

## Tethering with SOCKS proxy

With this method tethering is achieved by port forwarding from the phone to the PC. This is suitable only for browsing. For Firefox, you should set `network.proxy.socks_remote_dns` to `true` in `about:config` ( address bar )

### Tools needed

- The [android-tools](https://archlinux.org/packages/?name=android-tools) and [android-udev](https://archlinux.org/packages/?name=android-udev) packages
- USB connection cable from your phone to PC
- Either [Tetherbot](https://web.archive.org/web/20171121193952/http://graha.ms/androidproxy/), [Proxoid](https://code.google.com/p/proxoid/), or [Android Proxy Server](https://play.google.com/store/apps/details?id=cn.adonet.proxyevery)

### Instructions

#### Tetherbot

Tetherbot is *an experimental SOCKS proxy and Port Bouncer that should allow you to connect your laptop to the internet using the internet connection (EDGE, 3G or Wifi) of your T-Mobile G1 Cellphone.* It is discontinued and its website is down, but still can be accessed from Wayback Machine[\[1\]](https://web.archive.org/web/20171121193952/http://graha.ms/androidproxy/) where its APK can also be downloaded from.

In order to do SOCKS proxy via Tetherbot to connect your browser to the Internet, do:

1. For your phone, open the application *Tetherbot*, decline Phone & Storage permissions, and press the *Start Socks* button
2. Forward the port to your local computer:
   ```
   # adb forward tcp:1080 tcp:1080
   ```
3. Now go to your web browser's proxy settings, set a manual proxy configuration with the proxy host address `localhost` and port `1080`, leaving the rest blank.

> **Note:** Remember to disable these proxy settings in your web browser if you want to stop using your phone's connection.

#### Proxoid

Follow the instructions demonstrated in the following [link](https://www.linux-magazine.com/Online/Blogs/Productivity-Sauce/Tether-an-Android-Phone-Using-Proxoid).

#### Android Proxy Server

Currently available on the [Google Play store](https://play.google.com/store/apps/details?id=cn.adonet.proxyevery) and supports HTTP/HTTPS, Socks5, Shadowsocks, and TCP Relay proxies.

To initiate a SOCKS proxy to connect your browser to the Internet, do:

1. Open the app *Android Proxy Server*, and enable the *Socks5 Proxy* ticker
2. Forward the port to your local computer:
   ```
   # adb forward tcp:1088 tcp:1088
   ```
3. Now go to your web browser's proxy settings, set a manual proxy configuration with the proxy host address `localhost` and port `1088`, leaving the rest blank.

> **Note:** Remember to disable these proxy settings in your web browser if you want to stop using your phone's connection.
