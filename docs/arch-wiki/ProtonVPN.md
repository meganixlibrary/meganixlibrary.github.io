---
title: "ProtonVPN"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ProtonVPN"
license: "GFDL-1.3-or-later"
categories: ["VPN providers"]
revision: 871353
updated: "2026-04-16"
---

# ProtonVPN

**Related articles**

- [OpenVPN](OpenVPN.md)
- [WireGuard](WireGuard.md)
- [vopono](List_of_applications/Internet/network-connection.md#vpn-clients)

[ProtonVPN](https://www.protonvpn.com) is a VPN provider that utilizes the OpenVPN and WireGuard protocol.

## Installation

Install one of the following:

### OpenVPN

[Install](Help/Reading.md#installation-of-packages) the [openvpn](https://archlinux.org/packages/?name=openvpn) package, then follow the [OpenVPN setup](ProtonVPN.md#openvpn-setup).

### WireGuard

[Install](Help/Reading.md#installation-of-packages) the [wireguard-tools](https://archlinux.org/packages/?name=wireguard-tools) package. Ensure [systemd-resolvconf](https://archlinux.org/packages/?name=systemd-resolvconf) is also installed. Then follow the [WireGuard setup](ProtonVPN.md#wireguard-setup).

### Official ProtonVPN client

[Install](Help/Reading.md#installation-of-packages) [proton-vpn-gtk-app](https://archlinux.org/packages/?name=proton-vpn-gtk-app) for the GUI application, or [proton-vpn-cli](https://archlinux.org/packages/?name=proton-vpn-cli) for the CLI version.

The [network-manager-applet](https://archlinux.org/packages/?name=network-manager-applet) and [plasma-nm](https://archlinux.org/packages/?name=plasma-nm) packages may be installed for integration into the [GNOME](GNOME.md) and [Plasma](KDE/installation.md#plasma) [desktop environments](Desktop_environment.md), respectively.

You must also use [NetworkManager](NetworkManager.md), otherwise the VPN will not connect. You can still use your current [network manager](Network_configuration.md#network-managers), although running multiple network managers [is not recommended](Network_configuration.md#network-managers).

## Setup

### OpenVPN setup

Download one or more OpenVPN configuration files from [ProtonVPN Downloads page](https://account.protonvpn.com/downloads).

Copy the `*.ovpn` client configuration files into `/etc/openvpn/client/` and make backup of original.

Follow [OpenVPN#The update-systemd-resolved custom script](OpenVPN.md#the-update-systemd-resolved-custom-script) to make sure that all your network traffic uses VPN (Note: The steps mention a `client.conf` file, which corresponds to the `*.ovpn` files.) If you use systemd older than 229, follow [OpenVPN#The update-resolv-conf custom script](OpenVPN.md#the-update-resolv-conf-custom-script).

> **Note:** If you install [openvpn-update-systemd-resolved](https://aur.archlinux.org/packages/openvpn-update-systemd-resolved/) (AUR) in the step above, remember to delete the lines in the `*.ovpn` referring to `/etc/openvpn/scripts/update-systemd-resolved`, as the script is placed in `/usr/bin/update-systemd-resolved` instead

For usage instructions, see [Using OpenVPN](ProtonVPN.md#using-openvpn).

### WireGuard setup

Download WireGuard configuration files by signing into [ProtonVPN](https://account.protonvpn.com) and go to Downloads → WireGuard configuration.

Move the `.conf` files into `/etc/wireguard`. Some users have had issues if the `.conf` filename is too long, but a known error is that the dash `-` in the filename will prevent the config from being read. This is a problem, since ProtonVPN automatically puts dashes in your file upon download. You need to manually rename it to remove them.

If you have not already, [start/enable](Help/Reading.md#control-of-systemd-units) `systemd-resolved`.

## Usage

### Using OpenVPN

Connect to the VPN:

```
# openvpn /etc/openvpn/client/client_config_file.ovpn
```

Provide **OpenVPN / IKEv2 Username** from the [ProtonVPN Account page](https://account.protonvpn.com/account).

Press `Ctrl+c` to close the VPN connection.

### Using WireGuard

To add and bring up an interface, replace *CONFIG_FILE* with the configuration file, e.g. `/etc/wireguard/wgnet0.conf`:

```
# wg-quick up CONFIG_FILE
```

To check the status of the connection, run

```
# wg
```

To tear down and remove the interface:

```
# wg-quick down CONFIG_FILE
```

## Tips and tricks

### Enable VPN on boot

- **OpenVPN**: For systemd service configuration, see [OpenVPN#systemd service configuration](OpenVPN.md#systemd-service-configuration).
- **Wireguard**: For systemd service configuration, see [WireGuard#Persistent configuration](WireGuard.md#persistent-configuration).

### Only run certain applications through VPN with network namespaces

[vopono](List_of_applications/Internet/network-connection.md#vpn-clients) supports automatic configuration file generation for ProtonVPN, and allows you to run applications inside temporary network namespaces so only those run through the VPN.

#### Save login information

To retain VPN credentials for subsequent connections, create the following file with your own login information on two lines and place it in the directory where you will run the startup script listed above.

```
username
password
```

Then add the line `auth-user-pass login.conf` to any relevant `*.ovpn` files.

### SysTray/Indicator

For the system/tray indicator to work, ensure you have [installed](Help/Reading.md#installation-of-packages) [libappindicator](https://archlinux.org/packages/?name=libappindicator) and [gnome-shell-extension-appindicator](https://archlinux.org/packages/?name=gnome-shell-extension-appindicator).

### Prevent IPv6 leaks

ProtonVPN's servers default to using the IPv6 internet protocol with their [official Linux client](https://protonvpn.com/support/prevent-ipv6-vpn-leaks). If IPv6 leaks are observed, you can prevent them by blocking IPv6 traffics or disabling IPv6. See [IPv6#Disable IPv6](IPv6.md#disable-ipv6).

> **Note:** If using WireGuard, you may be able to modify the config to allow IPv6 traffic by following [this guide](https://gist.github.com/mikaeldui/12127c91ccece42ea375c9f42d94aa8a).

### Enable Port Forwarding

For paid ProtonVPN users, port forwarding can be enabled.

- For proton-vpn-gtk-app it is supported as a setting. When enabled, the forwarded port will be displayed when you connect to a server.
- For OpenVPN and Wireguard installations, refer to ProtonVPN's documentation to [enable port forwarding](https://protonvpn.com/support/port-forwarding-manual-setup/).

## Troubleshooting

### Official client will not connect

You may see an error message like “Unknown reason occurred.” when attempting to connect.

[Install](Help/Reading.md#installation-of-packages) [NetworkManager](NetworkManager.md) (and configure if needed), as it needs to be running for ProtonVPN official clients to connect, whether you are using the GUI or CLI application.

### "Invalid username." error

When signing in to ProtonVPN through the [proton-vpn-gtk-app](https://archlinux.org/packages/?name=proton-vpn-gtk-app), the error "Invalid username." may be thrown if your account password is greater than 72 characters or contains extended-ASCII characters.

To resolve the issue, access your account via the ProtonVPN website (<https://protonvpn.com/>) and update your password to one less than 72 characters, with no extended-ASCII characters.
