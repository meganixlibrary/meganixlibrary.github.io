---
title: "Network configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration"
license: "GFDL-1.3-or-later"
aliases: ["Network", "Network Configuration", "Networking"]
categories: ["Network configuration"]
revision: 884253
updated: "2026-09-03"
---

# Network configuration

**Related articles**

- [Domain name resolution](Domain_name_resolution.md)
- [Firewalls](Category/Firewalls.md)
- [Internet sharing](Internet_sharing.md)
- [Network Debugging](https://wiki.archlinux.org/title/Network_Debugging)
- [Router](Router.md)

This article describes how to configure network connections on [OSI layer 3](https://en.wikipedia.org/wiki/OSI_layer_3) and above. Medium-specifics are handled in the [/Ethernet](Network_configuration/Ethernet.md) and [/Wireless](Network_configuration/Wireless.md) subpages.

## Check the connection

> **This article or section needs expansion.** **Reason:** Step 4. is unclear, [#Routing table](Network_configuration.md#routing-table) does not explain what a correct setup looks like. (Discuss in [Talk:Network configuration](https://wiki.archlinux.org/title/Talk:Network_configuration))

To troubleshoot a network connection, go through the following conditions and ensure that you meet them:

1. Your [network interface](Network_configuration.md#network-interfaces) is listed and enabled. Otherwise, check the device driver – see [/Ethernet#Device driver](Network_configuration/Ethernet.md#device-driver) or [/Wireless#Device driver](Network_configuration/Wireless/device-driver.md).
2. You are connected to the network. The cable is plugged in or you are [connected to the wireless LAN](Network_configuration/Wireless.md).
3. Your network interface has an [IP address](Network_configuration.md#ip-addresses).
4. Your [routing table](Network_configuration.md#routing-table) is correctly set up.
5. You can [ping](Network_configuration.md#ping) a local IP address (e.g. your default gateway).
6. You can [ping](Network_configuration.md#ping) a public IP address (e.g. `9.9.9.9`, which is a DNS server operated by the Quad9 Foundation and is a convenient address to test with).
7. [Check if you can resolve domain names](Domain_name_resolution.md#resolve-a-domain-name-using-nss) (e.g. `archlinux.org`).

> **Note:** If your network is fine during installation but cannot ping in the new system, even having proper networking services (e.g. [NetworkManager](NetworkManager.md)) installed, check whether your network needs device authentication (e.g. school networks). If so, wait for roughly 2 hours and try again. The reason may be that after the installation the [hostname](Network_configuration.md#set-the-hostname) of the system is different from `archiso` which was used during installation, causing an authentication failure, therefore ignoring connection requests from the new system.

### Ping

[ping](https://en.wikipedia.org/wiki/Ping_%28networking_utility%29) is used to test if you can reach a host.

`$ ping www.example.com`
```
PING www.example.com (93.184.216.34) 56(84) bytes of data.
64 bytes from 93.184.216.34 (93.184.216.34): icmp_seq=1 ttl=56 time=11.632 ms
64 bytes from 93.184.216.34 (93.184.216.34): icmp_seq=2 ttl=56 time=11.726 ms
64 bytes from 93.184.216.34 (93.184.216.34): icmp_seq=3 ttl=56 time=10.683 ms
...
```

For every reply received, the *ping* utility will print a line like the above until you interrupt (`Ctrl+c`) it interactively. For more information see the [ping(8)](https://man.archlinux.org/man/ping.8) manual. Note that computers can be configured not to respond to ICMP echo requests. [\[1\]](https://unix.stackexchange.com/questions/412446/how-to-disable-ping-response-icmp-echo-in-linux-all-the-time)

If you receive an error message (see [ping error indications](https://en.wikipedia.org/wiki/Ping_%28networking_utility%29#Error_indications)) or no reply, this may be related to incomplete configuration, but also your default gateway or your Internet Service Provider (ISP). You can run a [traceroute](Network_tools.md#traceroute) to further diagnose the route to the host.

## Network management

To set up a network connection, go through the following steps:

1. Ensure your [network interface](Network_configuration.md#network-interfaces) is listed and enabled.
2. Connect to the network. Plug in the Ethernet cable or [connect to the wireless LAN](Network_configuration/Wireless.md).
3. Configure your network connection:
   - Most networks use the [Dynamic Host Configuration Protocol](https://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol) for network configuration. Clients can automatically obtain a dynamic or static IP address from the DHCP server via [a standalone DHCP client or using a network manager](Network_configuration.md#network-managers).
   - If the network does not have a DHCP server, you can configure a static IP address, routing table and DNS servers manually for each client. See [#Static IP address](Network_configuration.md#static-ip-address) for details.

> **Note:** The installation image uses:
> - [systemd-networkd](Systemd-networkd.md), which is configured as a DHCP client for [Ethernet](https://gitlab.archlinux.org/archlinux/archiso/-/blob/master/configs/releng/airootfs/etc/systemd/network/20-ethernet.network), [WLAN](https://gitlab.archlinux.org/archlinux/archiso/-/blob/master/configs/releng/airootfs/etc/systemd/network/20-wlan.network) and [WWAN](https://gitlab.archlinux.org/archlinux/archiso/-/blob/master/configs/releng/airootfs/etc/systemd/network/20-wwan.network) network interfaces.
> - [systemd-resolved](Systemd-resolved.md) for system-wide [DNS](Domain_name_resolution.md). See [systemd-resolved#DNS](Systemd-resolved.md#dns).

### Manual

#### iproute2

[iproute2](https://en.wikipedia.org/wiki/iproute2) is a dependency of the [base](https://archlinux.org/packages/?name=base) [meta package](https://wiki.archlinux.org/title/Meta_package_and_package_group#Difference_between_meta_package_and_package_group) and provides the [ip(8)](https://man.archlinux.org/man/ip.8) command-line interface, used to manage [network interfaces](Network_configuration.md#network-interfaces), [IP addresses](Network_configuration.md#ip-addresses) and the [routing table](Network_configuration.md#routing-table). Be aware that configuration made using `ip` will be lost after a reboot. For persistent configuration, you can automate *ip* commands using scripts and [systemd units](Systemd.md#writing-unit-files). Also note that `ip` commands can generally be abbreviated, for clarity they are however spelled out in this article.

> **Note:** Arch Linux has deprecated [net-tools](https://archlinux.org/packages/?name=net-tools) in favor of [iproute2](https://archlinux.org/packages/?name=iproute2).[\[2\]](https://archlinux.org/news/deprecation-of-net-tools/) See also [Deprecated Linux networking commands and their replacements](https://dougvitale.wordpress.com/2011/12/21/deprecated-linux-networking-commands-and-their-replacements/).

#### Static IP address

A static IP address can be configured with most standard [network managers](Network_configuration.md#network-managers) and also [dhcpcd](Dhcpcd.md).

To manually configure a static IP address, add an IP address as described in [#IP addresses](Network_configuration.md#ip-addresses), set up your [routing table](Network_configuration.md#routing-table) and [configure your DNS servers](Domain_name_resolution.md).

#### IP addresses

[IP addresses](https://en.wikipedia.org/wiki/IP_address) are managed using [ip-address(8)](https://man.archlinux.org/man/ip-address.8).

List IP addresses:

```
$ ip address show
```

Add an IP address to an interface:

```
# ip address add address/prefix_len broadcast + dev interface
```

Note that:

- the address is given in [CIDR notation](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing#CIDR_notation) to also supply a [subnet mask](https://en.wikipedia.org/wiki/Subnetwork)
- `+` is a special symbol that makes `ip` derive the [broadcast address](https://en.wikipedia.org/wiki/Broadcast_address) from the IP address and the subnet mask

> **Note:** Make sure manually assigned IP addresses do not conflict with DHCP assigned ones.

Delete an IP address from an interface:

```
# ip address del address/prefix_len dev interface
```

Delete all addresses matching a criteria, e.g. of a specific interface:

```
# ip address flush dev interface
```

> **Tip:** IPv4 addresses can be calculated with [ipcalc](https://jodies.de/ipcalc) ([ipcalc](https://archlinux.org/packages/?name=ipcalc)).

#### Routing table

The [routing table](https://en.wikipedia.org/wiki/Routing_table) is used to determine if you can reach an IP address directly or what gateway (router) you should use. If no other route matches the IP address, the [default gateway](https://en.wikipedia.org/wiki/Default_gateway) is used.

The routing table is managed using [ip-route(8)](https://man.archlinux.org/man/ip-route.8).

*PREFIX* is either a CIDR notation or `default` for the default gateway.

List IPv4 routes:

```
$ ip route show
```

List IPv6 routes:

```
$ ip -6 route show
```

Add a route:

```
# ip route add PREFIX via address dev interface
```

Delete a route:

```
# ip route del PREFIX via address dev interface
```

### Automatic

> **This article or section needs expansion.** **Reason:** Explain [SLAAC](https://en.wikipedia.org/wiki/SLAAC). (Discuss in [Talk:Network configuration](https://wiki.archlinux.org/title/Talk:Network_configuration))

Automatic network configuration is accomplished using [Dynamic Host Configuration Protocol](https://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol) (DHCP). The network's DHCP server provides IP address(es), the default gateway IP address(es) and optionally also DNS name servers upon request from the DHCP client.

See [Router#DNS and DHCP](Router.md#dns-and-dhcp) for a DHCP server comparison table.

#### Network managers

A network manager lets you manage network connection settings in so called network profiles to facilitate switching networks.

> **Tip:** You can check if a DHCPv4 server is running with [dhcping](https://archlinux.org/packages/?name=dhcping).

> **Note:** Each network interface should be managed by only one DHCP client or network manager, so it is advised to run only one DHCP client or network manager on the system.

| Software | Connection type | Connection type | Connection type | [Wireless authentication](Network_configuration/Wireless/authentication.md) | IP address, route and DNS management | IP address, route and DNS management | IP address, route and DNS management | Interface | Interface | Interface |
|---|---|---|---|---|---|---|---|---|---|---|
| **Software** | **[Ethernet](Network_configuration/Ethernet.md)** | **PPPoE** | **[Mobile broadband](Mobile_broadband_modem.md)** | **[Wireless authentication](Network_configuration/Wireless/authentication.md)** | **Static IP** | **DHCP client** | **[Domain name resolution](Domain_name_resolution.md)** | **CLI** | **TUI** | **GUI** |
| **[dhclient](https://archlinux.org/packages/?name=dhclient)¹** | Yes | No | No | No² | Yes | internal | Yes (writes `/etc/resolv.conf`) | No | No | No |
| **[dhcpcd](Dhcpcd.md)** | Yes | No | No | [Launches wpa_supplicant](Dhcpcd.md#10-wpa_supplicant)³ | Yes | internal | [Yes](Dhcpcd.md#etcresolvconf) (uses [resolvconf](Openresolv.md) or writes `/etc/resolv.conf`) | No | No | [dhcpcd-ui](https://aur.archlinux.org/packages/dhcpcd-ui/) (AUR) |
| **[ConnMan](ConnMan.md)** | Yes | [No](https://web.archive.org/web/20131231103723/https://01.org/jira/browse/CM-63) | Yes (via [ofono](https://aur.archlinux.org/packages/ofono/) (AUR)) | Yes (via [wpa_supplicant](https://archlinux.org/packages/?name=wpa_supplicant) or [iwd](ConnMan.md#using-iwd-instead-of-wpa_supplicant)) | Yes | internal | [Yes](ConnMan.md#dns-management) (runs a builtin resolver and writes `/etc/resolv.conf`) | [connmanctl(1)](https://man.archlinux.org/man/connmanctl.1) | [Yes](ConnMan.md#front-ends) | [Yes](ConnMan.md#front-ends) |
| **[netctl](Netctl.md)** | Yes | [Yes](Netctl.md#installation) (via [ppp](https://archlinux.org/packages/?name=ppp)) | Yes (via [ppp](https://archlinux.org/packages/?name=ppp)) | Yes (via [wpa_supplicant](https://archlinux.org/packages/?name=wpa_supplicant)) | Yes | [dhcpcd](https://archlinux.org/packages/?name=dhcpcd) or [dhclient](https://archlinux.org/packages/?name=dhclient) | [Yes](Netctl.md#etcresolvconf) (uses [resolvconf](Openresolv.md)) | [netctl(1)](https://man.archlinux.org/man/netctl.1) | [wifi-menu(1)](https://man.archlinux.org/man/wifi-menu.1)⁴ | No |
| **[NetworkManager](NetworkManager.md)** | Yes | [Yes](NetworkManager/installation.md#pppoe--dsl-support) (via [ppp](https://archlinux.org/packages/?name=ppp)) | [Yes](NetworkManager/installation.md#mobile-broadband-support) (via [modemmanager](https://archlinux.org/packages/?name=modemmanager)) | Yes (via [wpa_supplicant](https://archlinux.org/packages/?name=wpa_supplicant) or [iwd](NetworkManager/tips-and-tricks.md#using-iwd-as-the-wi-fi-backend)) | Yes | internal or [dhcpcd](https://archlinux.org/packages/?name=dhcpcd)⁵ | [Yes](NetworkManager/configuration.md#dns-management) (uses [systemd-resolved](Systemd-resolved.md), [resolvconf](Openresolv.md) or writes `/etc/resolv.conf`) | [nmcli(1)](https://man.archlinux.org/man/nmcli.1) | [nmtui(1)](https://man.archlinux.org/man/nmtui.1) | [Yes](NetworkManager/front-ends.md) |
| **[systemd-networkd](Systemd-networkd.md)** | Yes | [No](https://github.com/systemd/systemd/issues/481) | Yes (via [modemmanager](https://archlinux.org/packages/?name=modemmanager)) | [No](https://github.com/systemd/systemd/issues/32468)² | Yes | internal | Yes (uses [systemd-resolved](Systemd-resolved.md)) | [networkctl(1)](https://man.archlinux.org/man/networkctl.1) | No | No |
| **[wpa_supplicant](Wpa_supplicant.md)** | [IEEE 802.1X authentication](https://en.wikipedia.org/wiki/IEEE_802.1X) | No | No | Yes | No |  |  | [wpa_cli(8)](https://man.archlinux.org/man/wpa_cli.8) | No | [wpa_supplicant_gui](https://aur.archlinux.org/packages/wpa_supplicant_gui/) (AUR) |
| **[iwd](Iwd.md)** | [IEEE 802.1X authentication](https://en.wikipedia.org/wiki/IEEE_802.1X) | No | No | Yes | [Yes](Iwd.md#enable-built-in-network-configuration) | [internal](Iwd.md#enable-built-in-network-configuration) | [Yes](Iwd.md#select-dns-manager) (uses [systemd-resolved](Systemd-resolved.md) or [resolvconf](Openresolv.md)) | [iwctl(1)](https://man.archlinux.org/man/iwctl.1) | [impala](https://archlinux.org/packages/?name=impala) | [iwgtk](https://aur.archlinux.org/packages/iwgtk/) (AUR) |

1. No longer maintained as of early 2022. ISC advises no longer using it in production.
2. Wireless authentication can be configured separately with [wpa_supplicant](Wpa_supplicant.md) or [iwd](Iwd.md).
3. Wireless authentication must be configured separately with [wpa_supplicant](Wpa_supplicant.md).
4. Only Wi-Fi connections can be managed.
5. NetworkManager does not use dhcpcd for DHCPv6, see [NetworkManager#DHCP client](NetworkManager/configuration.md#dhcp-client).

## Network interfaces

Network interfaces are managed by [udev](Udev.md) and configured by [systemd.link(5)](https://man.archlinux.org/man/systemd.link.5) files. The default configuration assigns names to your [network interface controllers](https://en.wikipedia.org/wiki/Network_interface_controller) using [Predictable Network Interface Names](https://systemd.io/PREDICTABLE_INTERFACE_NAMES/), which prefixes interfaces names with `en` (wired/[Ethernet](https://en.wikipedia.org/wiki/Ethernet)), `wl` (wireless/[WLAN](https://en.wikipedia.org/wiki/Wireless_LAN)), or `ww` (mobile broadband/[WWAN](https://en.wikipedia.org/wiki/Wireless_WAN)). See [systemd.net-naming-scheme(7)](https://man.archlinux.org/man/systemd.net-naming-scheme.7).

> **Tip:**
> - The system `/usr/lib/systemd/network/99-default.link` is generally sufficient for most cases.
> - To change interface names, see [#Change interface name](Network_configuration.md#change-interface-name) and [#Revert to traditional interface names](Network_configuration.md#revert-to-traditional-interface-names).
> - You can run `udevadm test-builtin net_setup_link /sys/path/to/network/device` as the root user to diagnose problems with *.link* files.

> **Note:**
> - The predictable network interface names can change after adding or removing a PCIe device if the system firmware decides to renumber the devices. See [systemd issue 33347](https://github.com/systemd/systemd/issues/33347).
> - The [iwd](https://archlinux.org/packages/?name=iwd) package contains a *.link* file that disables predictable network interface names. Merely having it installed will prevent all network interfaces from being renamed to predictable names. See [iwd#Wireless device is not renamed by udev](Iwd.md#wireless-device-is-not-renamed-by-udev).

### Listing network interfaces

Both wired and wireless interface names can be found via `ls /sys/class/net` or `ip link`. Note that `lo` is the [virtual loopback interface](https://en.wikipedia.org/wiki/Loopback#Virtual_loopback_interface) and not used in making network connections.

Wireless device names can also be retrieved using `iw dev`. See also [/Wireless#Get the name of the interface](Network_configuration/Wireless/iw.md#get-the-name-of-the-interface).

If your network interface is not listed, make sure your device driver was loaded successfully. See [/Ethernet#Device driver](Network_configuration/Ethernet.md#device-driver) or [/Wireless#Device driver](Network_configuration/Wireless/device-driver.md).

### Enabling and disabling network interfaces

Network interfaces can be enabled or disabled using `ip link set interface up|down`, see [ip-link(8)](https://man.archlinux.org/man/ip-link.8).

To check the status of the interface `enp2s0`:

`$ ip link show dev enp2s0`
```
2: enp2s0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast master br0 state DOWN mode DEFAULT qlen 1000
...
```

The `UP` in `<BROADCAST,MULTICAST,UP,LOWER_UP>` is what indicates the interface is up, not the later `state DOWN`.

> **Note:** If your default route is through interface `enp2s0`, taking it down will also remove the route, and bringing it back up will not automatically re-establish the default route. See [#Routing table](Network_configuration.md#routing-table) for re-establishing it.

### Change interface name

> **This article or section needs expansion.** **Reason:** Suggest using an *alternative name* (altname), or assigning one, as an alternative to changing the interface name. (Discuss in [Talk:Network configuration](https://wiki.archlinux.org/title/Talk:Network_configuration))

> **Note:** When changing the naming scheme, do not forget to update all network-related configuration files and custom systemd unit files to reflect the change.

You can change the device name by defining the name manually with a [systemd.link(5)](https://man.archlinux.org/man/systemd.link.5) file. The file must be ordered lexicographically before `99-default.link`, for example:

`/etc/systemd/network/10-net0.link`
```
[Match]
PermanentMACAddress=aa:bb:cc:dd:ee:ff

[Link]
Name=net0
```

Alternatively, a udev rule can be used:

`/etc/udev/rules.d/10-network.rules`
```
SUBSYSTEM=="net", ACTION=="add", ATTR{address}=="aa:bb:cc:dd:ee:ff", NAME="net0"
```

These rules will be applied automatically at boot. To apply the change immediately, do a manual trigger of the udev rule on the `net` subsystem:

```
# udevadm trigger --verbose --subsystem-match=net --action=add
```

If you want to run a [test](Udev.md#testing-rules-before-loading) on the changes made, `udevadm --debug test /sys/class/net/*` can be of help.

> **Note:**
> - The priority of `Name` is lower than `NamePolicy`, so make sure the latter is unset/empty or the name will not be changed.
> - The network interface must be down before changing its name. [\[3\]](https://github.com/systemd/systemd/issues/26601)
> - To get the MAC address of each card, run `ip link`.
> - Make sure to use the lower-case MAC address hex values in your udev rules. It does not like upper-case.

If the network card has a dynamic MAC, you can use `Path` (which can be checked using `networkctl status interface_name`):

`/etc/systemd/network/10-net1.link`
```
[Match]
Path=pci-0000:01:00.0

[Link]
Name=net1
```

Or, use a udev rule with `DEVPATH`:

`/etc/udev/rules.d/10-network.rules`
```
SUBSYSTEM=="net", DEVPATH=="/devices/pci*/*1c.0/*/net/*", NAME="net1"
```

To get the `DEVPATH` of all currently-connected devices, see where the symlinks in `/sys/class/net/` lead. For example:

`$ file /sys/class/net/*`
```
/sys/class/net/enp0s20f0u4u1: symbolic link to ../../devices/pci0000:00/0000:00:14.0/usb2/2-4/2-4.1/2-4.1:1.0/net/enp0s20f0u4u1
/sys/class/net/enp0s31f6:     symbolic link to ../../devices/pci0000:00/0000:00:1f.6/net/enp0s31f6
/sys/class/net/lo:            symbolic link to ../../devices/virtual/net/lo
/sys/class/net/wlp4s0:        symbolic link to ../../devices/pci0000:00/0000:00:1c.6/0000:04:00.0/net/wlp4s0
```

The device path should match both the new and old device name, since the rule may be executed more than once on bootup. For example, in the given rule, `"/devices/pci*/*1c.0/*/net/en*"` would be wrong since it will stop matching once the name is changed to `net1`. Only the system-default rule will fire the second time around, causing the name to be changed back.

If you are using a USB network device (e.g. Android phone tethering) that has a dynamic MAC address and you want to be able to use different USB ports, you could use a rule that matched depending on vendor and model ID instead:

`/etc/systemd/network/20-net2.link`
```
[Match]
Property=ID_VENDOR_ID=12ab ID_MODEL_ID=3cd4

[Link]
Name=net2
```

or

`/etc/udev/rules.d/10-network.rules`
```
SUBSYSTEM=="net", ACTION=="add", ATTRS{idVendor}=="12ab", ATTRS{idProduct}=="3cd4", NAME="net2"
```

> **Note:** When choosing the static names **it should be avoided to use names in the format of "eth*X*" and "wlan*X*"**, because this may lead to race conditions between the kernel and udev during boot. Instead, it is better to use interface names that are not used by the kernel as default, e.g.: `net0`, `net1`, `wifi0`, `wifi1`. For further details please see the [systemd](https://systemd.io/PREDICTABLE_INTERFACE_NAMES/) documentation.

### Revert to traditional interface names

If you would prefer to retain traditional interface names such as `eth0`, [Predictable Network Interface Names](https://systemd.io/PREDICTABLE_INTERFACE_NAMES/) can be disabled by changing the default `NamePolicy` for udev's `net_setup_link` built-in:

`/etc/systemd/network/99-default.link.d/traditional-naming.conf`
```
[Link]
NamePolicy=keep kernel
```

Alternatively, `net_setup_link` can be completely disabled by masking the corresponding udev rule:

```
# ln -s /dev/null /etc/udev/rules.d/80-net-setup-link.rules
```

or by adding `net.ifnames=0` to the [kernel parameters](Kernel_parameters.md).

> **Note:** [systemd.link(5)](https://man.archlinux.org/man/systemd.link.5) relies on `net_setup_link` to work. Prefer to use the first approach unless you fully understand what you are doing.

### Set device MTU and queue length

> **The factual accuracy of this article or section is disputed.** **Reason:** Creating a `30-mtu.link` file means that `99-default.link` will not get applied. (Discuss in [Talk:Network configuration](https://wiki.archlinux.org/title/Talk:Network_configuration))

You can change the device [MTU](https://en.wikipedia.org/wiki/Maximum_transmission_unit) and queue length by defining manually with a [systemd.link(5)](https://man.archlinux.org/man/systemd.link.5) config. For example:

`/etc/systemd/network/30-mtu.link`
```
[Match]
Type=wlan

[Link]
MTUBytes=1500
TransmitQueueLength=2000
```

Or through a udev rule:

`/etc/udev/rules.d/10-network.rules`
```
ACTION=="add", SUBSYSTEM=="net", KERNEL=="wl*", ATTR{mtu}="1500", ATTR{tx_queue_len}="2000"
```

`MTUBytes`: Using a value larger than 1500 (so called [jumbo frames](https://en.wikipedia.org/wiki/jumbo_frame)) can significantly speed up your network transfers. Note that all network interfaces, including switches in the local network, must support the same MTU in order to use jumbo frames. For PPPoE, the MTU should not be larger than 1492. You can also set MTU via [systemd.netdev(5)](https://man.archlinux.org/man/systemd.netdev.5).

`TransmitQueueLength`: Small value for slower devices with a high latency like modem links and ISDN. High value is recommended for server connected over the high-speed internet connections that perform large data transfers.

## Set the hostname

A [hostname](https://en.wikipedia.org/wiki/Hostname) is a unique name created to identify a machine on a network, configured in `/etc/hostname`—see [hostname(5)](https://man.archlinux.org/man/hostname.5) and [hostname(7)](https://man.archlinux.org/man/hostname.7) for details. The file can contain the system's domain name, if any. To set the hostname, [edit](Help/Reading.md#append-add-create-edit) `/etc/hostname` to include a single line with `yourhostname`:

`/etc/hostname`
```
yourhostname
```

> **Tip:** For advice on choosing a hostname, see [RFC 1178](https://tools.ietf.org/html/rfc1178).

Alternatively, using [hostnamectl(1)](https://man.archlinux.org/man/hostnamectl.1):

```
# hostnamectl hostname yourhostname
```

To temporarily set the hostname (until reboot), use [hostname(1)](https://man.archlinux.org/man/hostname.1) from [inetutils](https://archlinux.org/packages/?name=inetutils):

```
# hostname yourhostname
```

To set the "pretty" hostname and other machine metadata, see [machine-info(5)](https://man.archlinux.org/man/machine-info.5).

### Local network hostname resolution

To make your machine accessible in your LAN via its hostname you can:

- edit the `/etc/hosts` file for every device in your LAN, see [hosts(5)](https://man.archlinux.org/man/hosts.5)
- set up a [DNS server](Category/Domain_Name_System.md) to resolve your hostname and make the LAN devices use it (e.g. via [DHCP](Router.md#dns-and-dhcp))
- or the easy way: use a [Zero-configuration networking](https://en.wikipedia.org/wiki/Zero-configuration_networking) service:
  - Hostname resolution via Microsoft's [NetBIOS](https://en.wikipedia.org/wiki/NetBIOS#Name_service). Provided by [Samba](Samba.md) on Linux. It only requires the `nmb.service`. Computers running Windows, macOS, or Linux with `nmb` running, will be able to find your machine.
  - Hostname resolution via [mDNS](https://en.wikipedia.org/wiki/Multicast_DNS). Provided by either `nss_mdns` with [Avahi](Avahi.md) (see [Avahi#Hostname resolution](Avahi.md#hostname-resolution) for setup details) or [systemd-resolved](Systemd-resolved.md). Computers running macOS, or Linux with Avahi or systemd-resolved running, will be able to find your machine. The older Win32 API does not support mDNS, which may prevent some older Windows applications from accessing your device.

## Tips and tricks

### Bonding or LAG

See [netctl](Netctl.md#bonding) or [systemd-networkd](Systemd-networkd.md#bonding-a-wired-and-wireless-interface), or [Wireless bonding](Wireless_bonding.md).

### IP address aliasing

IP aliasing is the process of adding more than one IP address to a network interface. With this, one node on a network can have multiple connections to a network, each serving a different purpose. Typical uses are virtual hosting of Web and FTP servers, or reorganizing servers without having to update any other machines (this is especially useful for nameservers).

#### Example

To manually set an alias, for some NIC, use [iproute2](https://archlinux.org/packages/?name=iproute2) to execute

```
# ip addr add 192.168.2.101/24 dev enp2s0 label enp2s0:1
```

To remove a given alias execute

```
# ip addr del 192.168.2.101/24 dev enp2s0:1
```

Packets destined for a subnet will use the primary alias by default. If the destination IP is within a subnet of a secondary alias, then the source IP is set respectively. Consider the case where there is more than one NIC, the default routes can be listed with `ip route`.

### Promiscuous mode

Toggling [promiscuous mode](https://en.wikipedia.org/wiki/Promiscuous_mode) will make a (wireless) NIC forward all traffic it receives to the OS for further processing. This is opposite to "normal mode" where a NIC will drop frames it is not intended to receive. It is most often used for advanced network troubleshooting and [packet sniffing](https://en.wikipedia.org/wiki/Packet_sniffing).

`/etc/systemd/system/promiscuous@.service`
```
[Unit]
Description=Set %i interface in promiscuous mode
After=network.target

[Service]
Type=oneshot
ExecStart=/usr/bin/ip link set dev %i promisc on
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
```

If you want to enable promiscuous mode on interface `enp2s0`, [enable](Help/Reading.md#control-of-systemd-units) `promiscuous@enp2s0.service`.

### Network debugging

#### Investigate sockets

*ss* is a utility to investigate network ports and is part of the [iproute2](https://archlinux.org/packages/?name=iproute2) package. It has a similar functionality to the [deprecated](https://archlinux.org/news/deprecation-of-net-tools/) netstat utility.

Common usage includes:

Display all TCP Sockets with service names:

```
$ ss -at
```

Display all TCP Sockets with port numbers:

```
$ ss -atn
```

Display all UDP Sockets:

```
$ ss -au
```

For more information see [ss(8)](https://man.archlinux.org/man/ss.8).

#### Tcpdump

[tcpdump](https://archlinux.org/packages/?name=tcpdump), and its underlying library [libpcap](https://archlinux.org/packages/?name=libpcap), are multi-platform user space interfaces to the packets on the network. It should be emphasized they do see, they can capture, any inbound packets that reach the local NIC. No matter if the local software [firewall](Category/Firewalls.md) is blocking those packets, or not. On the other hand, they can only see outbound packets the firewall passes through: [\[4\]](https://superuser.com/questions/925286/does-tcpdump-bypass-iptables)

A short, unintimidating introduction to tcpdump, with examples, is at: [\[5\]](https://wizardzines.com/zines/tcpdump/)

## Troubleshooting

### The TCP window scaling problem

TCP packets contain a "window" value in their headers indicating how much data the other host may send in return. This value is represented with only 16 bits, hence the window size is at most 64KiB. TCP packets are cached for a while (they have to be reordered), and as memory is (or used to be) limited, one host could easily run out of it.

Back in 1992, as more and more memory became available, [RFC:1323](https://tools.ietf.org/html/rfc1323) was written to improve the situation: Window Scaling. The "window" value, provided in all packets, will be modified by a Scale Factor defined once, at the very beginning of the connection. That 8-bit Scale Factor allows the Window to be up to 32 times higher than the initial 64KiB.

It appears that some broken routers and firewalls on the Internet are rewriting the Scale Factor to 0 which causes misunderstandings between hosts. The Linux kernel 2.6.17 introduced a new calculation scheme generating higher Scale Factors, virtually making the aftermaths of the broken routers and firewalls more visible.

The resulting connection is at best very slow or broken.

#### How to diagnose the problem

First of all, let us make it clear: this problem is odd. In some cases, you will not be able to use TCP connections (HTTP, FTP, ...) at all and in others, you will be able to communicate with some hosts (very few).

When you have this problem, the output from [dmesg](Core_utilities.md#essentials) is okay, logs are clean and `ip addr` will report normal status... and actually everything appears normal.

If you cannot browse any website, but you can ping some random hosts, chances are great that you are experiencing this problem: ping uses ICMP and is not affected by TCP problems.

You can try to use [Wireshark](Wireshark.md). You might see successful UDP and ICMP communications but unsuccessful TCP communications (only to foreign hosts).

#### Ways of fixing it

##### Bad

To fix it the bad way, you can change the `tcp_rmem` value, on which Scale Factor calculation is based. Although it should work for most hosts, it is not guaranteed, especially for very distant ones.

```
# sysctl -w net.ipv4.tcp_rmem="4096 87380 174760"
```

##### Good

Simply disable Window Scaling. Since Window Scaling is a nice TCP feature, it may be uncomfortable to disable it, especially if you cannot fix the broken router. There are several ways to disable Window Scaling, and it seems that the most bulletproof way (which will work with most kernels) is to add the following line to `/etc/sysctl.d/99-disable_window_scaling.conf` (see also [sysctl](Sysctl.md)):

```
net.ipv4.tcp_window_scaling = 0
```

##### Best

This problem is caused by broken routers/firewalls, so let us change them. Some users have reported that the broken router was their very own DSL router.

#### More about it

This section is based on the LWN article [TCP window scaling and broken routers](https://lwn.net/Articles/92727/) and an archived Kernel Trap article: [Window Scaling on the Internet](https://web.archive.org/web/20120426135627/http://kerneltrap.org:80/node/6723).

There are also several relevant threads on the LKML.

### local hostname is resolved over the network

[nss-myhostname(8)](https://man.archlinux.org/man/nss-myhostname.8) (an [NSS](Domain_name_resolution.md#name-service-switch) module provided by [systemd](Systemd.md) and enabled by default in `/etc/nsswitch.conf`) provides `localhost` and the local [hostname](Network_configuration.md#set-the-hostname) resolution to an IP address. Some software may, however, still instead read `/etc/hosts` directly; see [\[6\]](https://lists.debian.org/debian-devel/2013/07/msg00809.html) [\[7\]](https://bugzilla.mozilla.org/show_bug.cgi?id=87717#c55) for examples.

To prevent such software from unsafely resolving the local hostname over the network, add an entry for it to the [hosts(5)](https://man.archlinux.org/man/hosts.5) file:

`/etc/hosts`
```
127.0.0.1        localhost
::1              localhost
127.0.1.1        yourhostname
```

For a system with a permanent IP address, replace `127.0.1.1` with that permanent IP address. For a system with a [fully qualified domain name](https://en.wikipedia.org/wiki/Fully_qualified_domain_name), insert the fully qualified domain name before the hostname (see the following link for [the reasoning](https://www.debian.org/doc/manuals/debian-reference/ch05.en.html#_the_hostname_resolution)). For example:

`/etc/hosts`
```
127.0.0.1        localhost
::1              localhost
203.0.113.45     host1.fqdomain.example host1
```

> **Note:** The order of hostnames/aliases that follow the IP address in `/etc/hosts` is significant. The first string is considered the canonical hostname and may be appended with parent domains, where domain components are separated by a dot. All following strings on the same line are considered aliases. See [hosts(5)](https://man.archlinux.org/man/hosts.5) for more information.

## See also

- [Linux Network Administrators Guide](https://www.tldp.org/LDP/nag2/index.html)
- [Debian Reference: Network setup](https://www.debian.org/doc/manuals/debian-reference/ch05.en.html)
- [RHEL7: Networking Guide](https://access.redhat.com/documentation/en-US/Red_Hat_Enterprise_Linux/7/html/Networking_Guide/)
- [Monitoring and tuning the Linux Networking Stack: Receiving data](https://blog.packagecloud.io/eng/2016/06/22/monitoring-tuning-linux-networking-stack-receiving-data/)
- [Monitoring and tuning the Linux Networking Stack: Sending data](https://blog.packagecloud.io/eng/2017/02/06/monitoring-tuning-linux-networking-stack-sending-data/)
- [Tracing a packet journey using tracepoints, perf and eBPF](https://blog.yadutaf.fr/2017/07/28/tracing-a-packet-journey-using-linux-tracepoints-perf-ebpf/)
