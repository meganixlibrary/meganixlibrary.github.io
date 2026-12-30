---
title: "NetworkManager: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetworkManager#Installation"
license: "GFDL-1.3-or-later"
categories: ["Network managers", "DHCP"]
revision: 889227
updated: "2026-10-31"
part_of: "NetworkManager.md"
---

# NetworkManager: Installation

NetworkManager can be [installed](../Help/Reading.md#installation-of-packages) with the package [networkmanager](https://archlinux.org/packages/?name=networkmanager), which contains a daemon, a command line interface (*nmcli*) and a curses‐based interface (*nmtui*).

## Enable NetworkManager

After installation, you should [start/enable](../Help/Reading.md#control-of-systemd-units) `NetworkManager.service`. Once the NetworkManager daemon is started, it will automatically connect to any available "system connections" that have already been configured. Any "user connections" or unconfigured connections will need *nmcli* or an applet to configure and connect.

> **Note:**
> - Each network interface should be managed by only one [DHCP client or network manager](../Network_configuration.md#network-managers), so it is advised to run only one DHCP client or network manager on the system. Find a list of the currently running services with `systemctl --type=service` and then [stop](../Help/Reading.md#control-of-systemd-units) or reconfigure those that conflict.
> - If [systemd-resolved](../Systemd-resolved.md) is not [started](../Help/Reading.md#control-of-systemd-units), an error message will start flooding your logs. See [#Unit dbus-org.freedesktop.resolve1.service not found](troubleshooting.md#unit-dbus-orgfreedesktopresolve1service-not-found) for more info.

## Additional interfaces

- [nm-connection-editor](https://archlinux.org/packages/?name=nm-connection-editor) for a graphical user interface,
- [network-manager-applet](https://archlinux.org/packages/?name=network-manager-applet) for a system tray applet (see the [#nm-applet](front-ends.md#nm-applet) section).

## Mobile broadband support

NetworkManager uses [ModemManager](../Mobile_broadband_modem.md#modemmanager) for mobile broadband connection support.

[Install](../Help/Reading.md#installation-of-packages) [modemmanager](https://archlinux.org/packages/?name=modemmanager) and [usb_modeswitch](https://archlinux.org/packages/?name=usb_modeswitch). Afterwards [enable](../Help/Reading.md#control-of-systemd-units) and [start](../Help/Reading.md#control-of-systemd-units) `ModemManager.service`.

It may be necessary to [restart](../Help/Reading.md#control-of-systemd-units) `NetworkManager.service` for it to detect ModemManager. After you restart it, re-plug the modem again and it should be recognized.

Add connections from a front-end (e.g. [nm-connection-editor](https://archlinux.org/packages/?name=nm-connection-editor)) and select mobile broadband as the connection type. After selecting your ISP and billing plan, [APN](https://en.wikipedia.org/wiki/Access_Point_Name) and other settings should be filled in automatically using information from [mobile-broadband-provider-info](https://archlinux.org/packages/?name=mobile-broadband-provider-info).

## PPPoE / DSL support

[Install](../Help/Reading.md#installation-of-packages) [ppp](https://archlinux.org/packages/?name=ppp) package for PPPoE / DSL connection support. To actually add PPPoE connection, use `nm-connection-editor` and add new DSL/PPPoE connection.

## VPN support

NetworkManager since version 1.16 has native support for [WireGuard](../WireGuard.md), all it needs is the `wireguard` kernel module. Read the [WireGuard in NetworkManager blog post](https://blogs.gnome.org/thaller/2019/03/15/wireguard-in-networkmanager/) for details.

Support for other VPN types is based on a plug-in system. They are provided in the following packages:

- [networkmanager-openconnect](https://archlinux.org/packages/?name=networkmanager-openconnect) for [OpenConnect](../OpenConnect.md)
- [networkmanager-openvpn](https://archlinux.org/packages/?name=networkmanager-openvpn) for [OpenVPN](../OpenVPN.md)
- [networkmanager-pptp](https://archlinux.org/packages/?name=networkmanager-pptp) for [PPTP Client](../PPTP_Client.md)
- [networkmanager-strongswan](https://archlinux.org/packages/?name=networkmanager-strongswan) for [strongSwan](../StrongSwan.md)
- [networkmanager-vpnc](https://archlinux.org/packages/?name=networkmanager-vpnc)
- [networkmanager-fortisslvpn](https://aur.archlinux.org/packages/networkmanager-fortisslvpn/) (AUR)
- [networkmanager-iodine-git](https://aur.archlinux.org/packages/networkmanager-iodine-git/) (AUR)
- [networkmanager-libreswan](https://aur.archlinux.org/packages/networkmanager-libreswan/) (AUR)
- [networkmanager-l2tp](https://archlinux.org/packages/?name=networkmanager-l2tp)
- [networkmanager-ssh](https://aur.archlinux.org/packages/networkmanager-ssh/) (AUR)
- [network-manager-sstp](https://archlinux.org/packages/?name=network-manager-sstp)

> **Warning:** There are a lot of [bugs](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/issues?search=VPN&state=opened) related to VPN support. Check the daemon processes options set via the GUI correctly and double-check with each package release.

> **Note:**
> - To have fully functioning DNS resolution when using VPN, you should set up [conditional forwarding](configuration.md#dns-caching-and-conditional-forwarding).
> - These plug-ins may not have a documented command line interface, or may not work at all without an applet running. This is not an issue if you are using a regular desktop environment; if you are not, you should run [#nm-applet](front-ends.md#nm-applet) while configuring or activating the connection so that you get the necessary dialogues. [\[1\]](https://bbs.archlinux.org/viewtopic.php?id=246698)
