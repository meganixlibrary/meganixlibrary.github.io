---
title: "Network configuration/Wireless: Authentication"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration/Wireless#Authentication"
license: "GFDL-1.3-or-later"
aliases: ["Wi-Fi", "Wireless", "Wireless network configuration"]
categories: ["Wireless networking", "Network configuration"]
revision: 886317
updated: "2026-09-27"
part_of: "Network_configuration/Wireless.md"
---

# Network configuration/Wireless: Authentication

> **This article or section needs expansion.** **Reason:** Add [Opportunistic Wireless Encryption (OWE) a.k.a. Enhanced Open](https://en.wikipedia.org/wiki/Opportunistic_Wireless_Encryption). Warn against WEP and open networks. (Discuss in [Talk:Network configuration/Wireless](https://wiki.archlinux.org/title/Talk:Network_configuration/Wireless))

There are mainly two options for Wi-Fi authentication on Linux: [wpa_supplicant](../../Wpa_supplicant.md) and [iwd](../../Iwd.md).

## WPA2 Personal

WPA2 Personal, a.k.a. WPA2-PSK, is a mode of [Wi-Fi Protected Access](https://en.wikipedia.org/wiki/Wi-Fi_Protected_Access).

You can authenticate to WPA2 Personal networks using [wpa_supplicant](../../Wpa_supplicant.md) or [iwd](../../Iwd.md), or connect using a [network manager](../../Network_configuration.md#network-managers). If you only authenticated to the network, then to have a fully functional connection, you will still need to assign the IP address(es) and routes either [manually](../../Network_configuration.md#static-ip-address) or using a [DHCP](../../Network_configuration.md#network-managers) client.

## WPA2 Enterprise

*WPA2 Enterprise* is a mode of [Wi-Fi Protected Access](https://en.wikipedia.org/wiki/Wi-Fi_Protected_Access). It provides better security and key management than *WPA2 Personal*, and supports other enterprise-type functionality, such as VLANs and [NAP](https://en.wikipedia.org/wiki/Network_Access_Protection). However, it requires an authentication server, called [RADIUS](https://en.wikipedia.org/wiki/RADIUS) server, to handle the authentication of users. This is in contrast to Personal mode which does not require anything beyond the wireless router or access points (APs), and uses a single passphrase or password for all users.

The Enterprise mode enables users to log onto the Wi-Fi network with a username and password and/or a digital certificate. Since each user has a dynamic and unique encryption key, it also helps to prevent user-to-user snooping on the wireless network, and improves encryption strength.

This section describes the configuration of [network clients](../../Network_configuration.md#network-managers) to connect to a wireless access point with WPA2 Enterprise mode. See [Software access point#RADIUS](../../Software_access_point.md#radius) for information on setting up an access point itself.

> **Note:** Enterprise mode requires a more complex client configuration, whereas Personal mode only requires entering a passphrase when prompted. Clients likely need to install the server’s CA certificate (plus per-user certificates if using EAP-TLS), and then manually configure the wireless security and 802.1X authentication settings.

For a comparison of protocols, see the following [table](https://deployingradius.com/documents/protocols/compatibility.html).

> **Warning:** It is possible to use WPA2 Enterprise without the client checking the server CA certificate. However, you should always seek to do so, because without authenticating the access point, the connection can be subject to a man-in-the-middle attack. This may happen because while the connection handshake itself may be encrypted, the most widely used setups transmit the password itself either in plain text or the easily breakable [#MS-CHAPv2](authentication.md#ms-chapv2). Hence, the client might send the password to a malicious access point which then proxies the connection.

### MS-CHAPv2

WPA2-Enterprise wireless networks demanding MSCHAPv2 type-2 authentication with PEAP sometimes require [pptpclient](https://archlinux.org/packages/?name=pptpclient) in addition to the stock [ppp](https://archlinux.org/packages/?name=ppp) package. [netctl](../../Netctl.md) seems to work out of the box without ppp-mppe, however. In either case, usage of MSCHAPv2 is discouraged as it is highly vulnerable, although using another method is usually not an option.

### eduroam

[eduroam](https://en.wikipedia.org/wiki/eduroam) is an international roaming service for users in research, higher education and further education, based on WPA2 Enterprise.

> **Note:**
> - Check connection details **first** with your institution before applying any profiles listed in this section. Example profiles are not guaranteed to work or match any security requirements.
> - When storing connection profiles unencrypted, it is recommended restrict read access to the root account by specifying `chmod 600 profile` as root.
> - If authentication keeps failing with NetworkManager, try setting `phase1-auth-flags=32` for TLS 1.0 or `phase1-auth-flags=64` for TLS 1.1, as described in [\[2\]](https://bbs.archlinux.org/viewtopic.php?pid=2104709#p2104709) and [NetworkManager#WPA Enterprise connections fail to authenticate with OpenSSL "unsupported protocol" error](../../NetworkManager/troubleshooting.md#wpa-enterprise-connections-fail-to-authenticate-with-openssl-unsupported-protocol-error).

> **Tip:** Configuration for [NetworkManager](../../NetworkManager.md) can be generated with the [eduroam Configuration Assistant Tool](https://cat.eduroam.org/). It requires [python](https://archlinux.org/packages/?name=python) and [python-dbus](https://archlinux.org/packages/?name=python-dbus) to be installed.

### Manual/automatic setup

- [wpa_supplicant](../../Wpa_supplicant.md#advanced-usage) can be configured directly by its configuration file or using its CLI/GUI front ends and used in combination with a DHCP client. See the examples in `/usr/share/doc/wpa_supplicant/wpa_supplicant.conf` for configuring the connection details.
- [iwd#WPA Enterprise](../../Iwd.md#wpa-enterprise)
- [NetworkManager](../../NetworkManager.md) can create WPA2 Enterprise profiles with *nmcli*, *nmtui* or the [graphical front ends](../../NetworkManager/front-ends.md).
- [ConnMan](../../ConnMan.md) needs a separate configuration file before [connecting](../../ConnMan.md#wi-fi) to the network. See [connman-service.config(5)](https://man.archlinux.org/man/connman-service.config.5) and [ConnMan#Connecting to eduroam (802.1X)](../../ConnMan.md#connecting-to-eduroam-8021x) for details.
- [netctl](../../Netctl.md) supports wpa_supplicant configuration through blocks included with `WPAConfigSection=`. See [netctl.profile(5)](https://man.archlinux.org/man/netctl.profile.5) for details.
  > **Note:** Special quoting rules apply: see [netctl.profile(5) § SPECIAL QUOTING RULES](https://man.archlinux.org/man/netctl.profile.5#SPECIAL_QUOTING_RULES).

  > **Tip:** Custom certificates can be specified by adding the line `'ca_cert="/path/to/special/certificate.cer"'` in `WPAConfigSection`.

## WPA3 Personal

WPA3 Personal, a.k.a. WPA3-SAE, is a mode of [Wi-Fi Protected Access](https://en.wikipedia.org/wiki/Wi-Fi_Protected_Access#WPA3).

Both [wpa_supplicant](../../Wpa_supplicant.md) and [iwd](../../Iwd.md) support WPA3 Personal.

## WPA3 Enterprise

WPA3 Enterprise is a mode of [Wi-Fi Protected Access](https://en.wikipedia.org/wiki/Wi-Fi_Protected_Access#WPA3).

[wpa_supplicant](../../Wpa_supplicant.md) (since version 2:2.10-8) supports WPA3 Enterprise. See [FS#65314](https://bugs.archlinux.org/task/65314).
