---
title: "NetworkManager: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetworkManager#Troubleshooting"
license: "GFDL-1.3-or-later"
categories: ["Network managers", "DHCP"]
revision: 889227
updated: "2026-10-31"
part_of: "NetworkManager.md"
---

# NetworkManager: Troubleshooting

## No prompt for password of secured Wi-Fi networks

When trying to connect to a secured Wi-Fi network, no prompt for a password is shown and no connection is established. This happens when no keyring package is installed. An easy solution is to install [gnome-keyring](https://archlinux.org/packages/?name=gnome-keyring). If you want the passwords to be stored in encrypted form, follow [GNOME Keyring](../GNOME/Keyring.md) to set up the *gnome-keyring-daemon*.

## Network management disabled

When NetworkManager shuts down but the pid (state) file is not removed, you will see a `Network management disabled` message. If this happens, remove the file manually:

```
# rm /var/lib/NetworkManager/NetworkManager.state
```

## Problems with internal DHCP client

If you have problems with getting an IP address using the internal DHCP client, consider using another DHCP client, see [#DHCP client](configuration.md#dhcp-client) for instructions. This workaround might solve problems in big wireless networks like eduroam.

## 3G modem not detected

See [Mobile broadband modem#NetworkManager](../Mobile_broadband_modem.md#networkmanager).

## Switching off WLAN on laptops

Sometimes NetworkManager will not work when you disable your Wi-Fi adapter with a switch on your laptop and try to enable it again afterwards. This is often a problem with *rfkill*. To check if the driver notifies *rfkill* about the wireless adapter's status, use:

```
$ watch -n1 rfkill list all
```

If one identifier stays blocked after you switch on the adapter you could try to manually unblock it with (where X is the number of the identifier provided by the above output):

```
# rfkill event unblock X
```

## Static IP address settings revert to DHCP

> **This article or section is out of date.** **Reason:** This section is [added in 2010](https://wiki.archlinux.org/title/Special:Diff/119236) and describes an ancient version of *nm-applet*. Is this still relevant in 2024? (Discuss in [Talk:NetworkManager](https://wiki.archlinux.org/title/Talk:NetworkManager))

Due to an unresolved bug, when changing default connections to a static IP address, `nm-applet` may not properly store the configuration change, and will revert to automatic DHCP.

To work around this issue you have to edit the default connection (e.g. "Auto eth0") in `nm-applet`, change the connection name (e.g. "my eth0"), uncheck the "Available to all users" checkbox, change your static IP address settings as desired, and click **Apply**. This will save a new connection with the given name.

Next, you will want to make the default connection not connect automatically. To do so, run `nm-connection-editor` (**not** as root). In the connection editor, edit the default connection (e.g. "Auto eth0") and uncheck "Connect automatically". Click **Apply** and close the connection editor.

## Cannot edit connections as normal user

See [#Set up PolicyKit permissions](configuration.md#set-up-policykit-permissions).

## Forget hidden wireless network

Since hidden networks are not displayed in the selection list of the Wireless view, they cannot be forgotten (removed) with the GUI. You can delete one with the following command:

```
# rm /etc/NetworkManager/system-connections/SSID.nmconnection
```

This also works for any other connection.

## VPN not working in GNOME

When setting up OpenConnect or vpnc connections in NetworkManager while using GNOME, you will sometimes never see the dialog box pop up and the following error appears in `/var/log/errors.log`:

```
localhost NetworkManager[399]: <error> [1361719690.10506] [nm-vpn-connection.c:1405] get_secrets_cb(): Failed to request VPN secrets #3: (6) No agents were available for this request.
```

This is caused by the GNOME NetworkManager Applet expecting dialog scripts to be at `/usr/lib/gnome-shell`, when NetworkManager's packages put them in `/usr/lib/networkmanager`. As a "temporary" fix (this bug has been around for a while now), make the following symlink(s):

- For OpenConnect: `ln -s /usr/lib/nm-openconnect-auth-dialog /usr/lib/gnome-shell/`
- For VPNC (i.e. Cisco VPN): `ln -s /usr/lib/nm-vpnc-auth-dialog /usr/lib/gnome-shell/`

This may need to be done for any other NetworkManager VPN plugins as well, but these are the two most common.

## Automatic connect to VPN on boot is not working

The problem occurs when the system (i.e. NetworkManager running as the root user) tries to establish a VPN connection, but the password is not accessible because it is stored in the GNOME Keyring of a particular user.

A solution is to keep the password to your VPN in plaintext, as described in step (2.) of [#Use dispatcher to connect to a VPN after a network connection is established](network-services-with-networkmanager-dispatcher.md#use-dispatcher-to-connect-to-a-vpn-after-a-network-connection-is-established).

You do not need to use the dispatcher described in step (1.) to auto-connect anymore, if you use the new "auto-connect VPN" option from the `nm-applet` GUI.

## systemd bottleneck

Over time the log files (`/var/log/journal`) can become very large. This can have a big impact on boot performance when using NetworkManager, see: [systemd#Boot time increasing over time](../Systemd.md#boot-time-increasing-over-time).

## Regular network disconnects, latency and lost packets (Wi-Fi)

NetworkManager does a scan every 2 minutes.

Some Wi-Fi drivers have issues when scanning for base stations whilst connected/associated. Symptoms include VPN disconnects/reconnects and lost packets, web pages failing to load and then refresh fine.

Running `journalctl -f` as root will indicate that this is taking place, messages like the following will be contained in the logs at regular intervals.

```
NetworkManager[410]: <info>  (wlp3s0): roamed from BSSID 00:14:48:11:20:CF (my-wifi-name) to (none) ((none))
```

If roaming is not important, the periodic scanning behavior can be disabled by locking the BSSID of the access point in the Wi-Fi connection profile.

## Unable to turn on Wi-Fi with Lenovo laptop (IdeaPad, Legion, etc.)

There is an issue with the `ideapad_laptop` module on some Lenovo models due to the Wi-Fi driver incorrectly reporting a soft block. The card can still be manipulated with `netctl`, but managers like NetworkManager break. You can verify that this is the problem by checking the output of `rfkill list` after toggling your hardware switch and seeing that the soft block persists.

> **The factual accuracy of this article or section is disputed.** **Reason:** Try to use `rfkill.default_state` and `rfkill.master_switch_mode` (see [kernel-parameters.html](https://docs.kernel.org/admin-guide/kernel-parameters.html)) to fix the rfkill problem. (Discuss in [Talk:NetworkManager](https://wiki.archlinux.org/title/Talk:NetworkManager))

[Unloading](../Kernel_module.md) the `ideapad_laptop` module should fix this. (**warning**: this may disable the laptop keyboard and touchpad also!).

## nm-applet disappears in i3wm

If you use the `xfce4-notifyd.service` for notifications you must [edit](../Systemd.md#editing-provided-units) the unit and add the following:

`/etc/systemd/user/xfce4-notifyd.service.d/display_env.conf`
```
[Service]
Environment="DISPLAY=:0.0"
```

After reloading the daemons [restart](../Help/Reading.md#control-of-systemd-units) `xfce4-notifyd.service`. Exit i3 and start it back up again and the applet should show on the tray.

## Unit dbus-org.freedesktop.resolve1.service not found

If `systemd-resolved.service` is not started, NetworkManager will try to start it using D-Bus and fail:

```
dbus-daemon[991]: [system] Activating via systemd: service name='org.freedesktop.resolve1' unit='dbus-org.freedesktop.resolve1.service' requested by ':1.23' (uid=0 pid=1012 comm="/usr/bin/NetworkManager --no-daemon ")
dbus-daemon[991]: [system] Activation via systemd failed for unit 'dbus-org.freedesktop.resolve1.service': Unit dbus-org.freedesktop.resolve1.service not found.
dbus-daemon[991]: [system] Activating via systemd: service name='org.freedesktop.resolve1' unit='dbus-org.freedesktop.resolve1.service' requested by ':1.23' (uid=0 pid=1012 comm="/usr/bin/NetworkManager --no-daemon ")
```

This is because NetworkManager will try to send DNS information to [systemd-resolved](../Systemd-resolved.md) regardless of the `main.dns=` setting in [NetworkManager.conf(5)](https://man.archlinux.org/man/NetworkManager.conf.5).[\[10\]](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/commit/d4eb4cb45f41b1751cacf71da558bf8f0988f383)

This can be disabled with a configuration file in `/etc/NetworkManager/conf.d/`:

`/etc/NetworkManager/conf.d/no-systemd-resolved.conf`
```
[main]
systemd-resolved=false
```

See [FS#62138](https://bugs.archlinux.org/task/62138).

## Secrets were required, but not provided

If you received the following error when attempting to connect to a network:

`$ nmcli device wifi connect SSID password password`
```
Error: Connection activation failed: (7) Secrets were required, but not provided
```

This error can have numerous causes and you should read the [journal](../Systemd/Journal.md) (filter it with `-u NetworkManager`). For example, if NetworkManager took too long to establish connection, it will believe that the password is incorrect:

```
NetworkManager[1372]: <warn>  [1643991888.3808] device (wlan0): Activation: (wifi) association took too long
NetworkManager[1372]: <info>  [1643991888.3809] device (wlan0): state change: config -> need-auth (reason 'none', sys-iface-state: 'managed')
NetworkManager[1372]: <warn>  [1643991888.3838] device (wlan0): Activation: (wifi) asking for new secrets
```

You can try deleting the connection profile and creating a new one:

```
$ nmcli connection delete SSID
$ nmcli device wifi connect SSID password password
```

You can also try disabling MAC address randomization:

`/etc/NetworkManager/conf.d/wifi_rand_mac.conf`
```
[device]
wifi.scan-rand-mac-address=no
```

## Failed to request VPN secrets

If you get this error:

```
Failed to request VPN secrets #1: No agents were available for this request.
```

It is either because the password is empty or you have to [set up PolicyKit permissions](configuration.md#set-up-policykit-permissions).

## OpenVPN connections fail with OpenSSL "ca md too weak" error

Since [openssl](https://archlinux.org/packages/?name=openssl) was updated to version 3, certificates generated with legacy cryptographic algorithms are rejected by default. Attempting to use [networkmanager-openvpn](https://archlinux.org/packages/?name=networkmanager-openvpn) with such a setup can result in the following error in the logs:

```
nm-openvpn[14359]: OpenSSL: error:0A00018E:SSL routines::ca md too weak
nm-openvpn[14359]: Cannot load certificate file /home/archie/.local/share/networkmanagement/certificates/my_issued_cert.crt
nm-openvpn[14359]: Exiting due to fatal error
```

The correct approach is to have the OpenVPN server administrator generate and re-issue more secure certificates. However, as an immediate work-around, OpenVPN requires `tls-cipher "DEFAULT:@SECLEVEL=0"`. This may not be possible through the plugin GUI, but it is possible with *nmcli*. Separately, you will also need to enable the *legacy* provider in OpenSSL.

Firstly, obtain the name of the VPN connection with the issue, from the output of the following:

```
$ nmcli connection show
```

Assuming the connection name is *vpn.example.com*, use *nmcli* like so:

```
$ nmcli connection modify vpn.example.com +vpn.data tls-cipher=DEFAULT:@SECLEVEL=0
```

The change should instantly be reflected in `/etc/NetworkManager/system-connections/vpn.example.com.nmconnection`.

As for OpenSSL, edit `/etc/ssl/openssl.cnf` as described on the [OpenSSL wiki](https://wiki.openssl.org/index.php/OpenSSL_3.0#Providers).

Specifically, at the end of the `[provider_sect]` section add `legacy = legacy_sect`. Under `[default_sect]` uncomment `activate = 1`. Lastly, add a new section `[legacy_sect]` that also contains the line `activate = 1`. Excluding most other preexisting configuration sections, the end result will look something like:

`/etc/ssl/openssl.cnf`
```
openssl_conf = openssl_init

[openssl_init]
providers = provider_sect

[provider_sect]
default = default_sect
legacy = legacy_sect

[default_sect]
activate = 1

[legacy_sect]
activate = 1
```

Finally, [restart](../Help/Reading.md#control-of-systemd-units) the `NetworkManager.service` to have the new OpenSSL configuration take effect.

## WPA Enterprise connections fail to authenticate with OpenSSL "unsupported protocol" error

Since [openssl](https://archlinux.org/packages/?name=openssl) was updated to version 3, "SSL 3, TLS 1.0, TLS 1.1, and DTLS 1.0 only work at security level 0" [by default](https://www.openssl.org/news/openssl-3.0-notes.html). Attempting to authenticate to a Wi-Fi network only supporting older standards results in the following error in the logs:

```
wpa_supplicant[3320]: SSL: SSL3 alert: write (local SSL3 detected an error):fatal:protocol version
wpa_supplicant[3320]: OpenSSL: openssl_handshake - SSL_connect error:0A000102:SSL routines::unsupported protocol
wpa_supplicant[3320]: wlp3s0: CTRL-EVENT-EAP-FAILURE EAP authentication failed
```

The correct approach is to convince the institution's administrator to upgrade the encrypted networking tunnel protocol to TLS 1.3 and optionally drop support for deprecated security standards, including TLS 1.0/1.1, DTLS 1.0 and SSL 1-3. However, as an immediate workaround, there are multiple ways to allow TLS 1.0 and/or 1.1 by default. One way would be to manually patch or revert the breaking changes in OpenSSL ([\[11\]](https://github.com/openssl/openssl/commit/7bf2e4d7f0c7ae19b7a8c416910886a7171e9820)). As this also lowers security for all other programs using OpenSSL level 1, it is not recommended. Instead, one can directly set the level used by wpa_supplicant, like described in [BBS#286417](https://bbs.archlinux.org/viewtopic.php?id=286417#p2104492). To only change the affected connection, it is possible to set `phase1-auth-flags=32` or `phase1-auth-flags=64` in the `[802-1x]` section of the connection's configuration file. This may not be possible through GUIs, but it is possible with *nmcli*.

Firstly, obtain the name of the Wi-Fi connection with the issue, from the output of the following:

```
$ nmcli connection show
```

Assuming the connection uses TLS 1.0 and its name is *Example Wi-Fi*, use *nmcli* like so:

```
$ nmcli connection modify 'Example Wi-Fi' 802-1x.phase1-auth-flags 32
```

And for a TLS 1.1 connection, type "64" instead:

```
$ nmcli connection modify 'Example Wi-Fi' 802-1x.phase1-auth-flags 64
```

> **Note:** The number you type in refers to the number you get from raising 2 to the power of **n**. Here, **n** is the index of the network authentication bit octet, read from right to left. Flipping the fifth bit enables TLS 1.0 **\[log(2) 32\]** and flipping the sixth bit enables TLS 1.1 **\[log(2) 64\]**.

The change should instantly be reflected in `/etc/NetworkManager/system-connections/Example Wi-Fi.nmconnection`.

Finally, [restart](../Help/Reading.md#control-of-systemd-units) the `NetworkManager.service` to have the new OpenSSL configuration take effect.
