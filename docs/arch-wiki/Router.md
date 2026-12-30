---
title: "Router"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Router"
license: "GFDL-1.3-or-later"
categories: ["Firewalls", "Network sharing"]
revision: 872040
updated: "2026-04-25"
---

# Router

This article is a tutorial for turning a computer into an internet [gateway](https://en.wikipedia.org/wiki/Gateway_%28telecommunications%29)/[router](https://en.wikipedia.org/wiki/Router_%28computing%29). To strengthen its security it should not run **any** services available to the outside world. Towards the LAN, run only gateway specific services; especially do not run httpd, ftpd, samba, nfsd, etc. as those belong on a server in the LAN since they introduce security risks.

This article does not attempt to show how to set up a shared connection between two machines using cross-over cables. For a simple internet sharing solution, see [Internet sharing](Internet_sharing.md).

> **Note:** Throughout the article, **intern0** and **extern0** are used as names for the network interfaces. The reasoning is further explained in [#Persistent interface naming](Router.md#persistent-interface-naming).

## Hardware requirements

- See [Partitioning#Partition scheme](Partitioning.md#partition-scheme) for advice on the minimum required disk space.
- At least two physical network interfaces: a gateway connects two networks with each other (actually a router can be made using a single physical interface that underlays two [VLAN](VLAN.md) interfaces and is connected to a VLAN-aware switch, so-called router-on-a-stick configuration, but it is not covered in this article). You will need to be able to connect those networks to the same physical computer. One interface must connect to the external network, while the other connects to the internal network.
- A hub, switch or UTP cable: You need a way to connect the other computers to the gateway

## Network interface configuration

### Persistent interface naming

systemd automatically chooses unique interface names for all your interfaces. These are persistent and will not change when you reboot. However you might want to rename your interfaces e.g. in order to highlight their different networks to which they connect. Throughout the following sections of this guide, the convention stated below is used:

- **intern0**: the network card connected to the LAN. On an actual computer it will probably have the name enp2s0, enp1s1, etc.
- **extern0**: the network card connected to the external network (or WAN). It will probably have the name enp2s0, enp1s1, etc.

You may change the assigned names of your devices by following [Network configuration#Change interface name](Network_configuration.md#change-interface-name). Due to the example-rich nature of this article, you might want to choose the names above.

### IP configuration

#### With netctl

Now you will need to configure the network interfaces. One way to do so, is using [netctl](Netctl.md) profiles. You will need to create two profiles.

> **Note:** If you will be connecting to the Internet only via PPPoE (you have one WAN port) you **do not need** to setup or enable the extern0-profile. See below for more information on configuring PPPoE.

`/etc/netctl/extern0-profile`
```
Description='Public Interface.'
Interface=extern0
Connection=ethernet
IP=dhcp
```

`/etc/netctl/intern0-profile`
```
Description='Private Interface'
Interface=intern0
Connection=ethernet
IP=static
Address=('10.0.0.1/24')
```

> **Note:** The example configuration above assumes a full subnet. If you are building the gateway for a small amount of people, you will want to change the [CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) suffix to accommodate a smaller range. For example `/27` will give you `10.0.0.1` to `10.0.0.30`. There are many CIDR calculators, online and offline, for example [sipcalc](https://aur.archlinux.org/packages/sipcalc/) (AUR).

> **Tip:** Use `SkipNoCarrier=yes` in the LAN profile to make sure the connection is enabled even when the guest on LAN is not yet up.

Next, we set up the interfaces with netctl:

```
# netctl enable extern0-profile
# netctl enable intern0-profile
```

#### With systemd-networkd

A straight-forward and simple way to configure network interfaces is via [systemd-networkd](Systemd-networkd.md).

- Apply a [DHCP client configuration](Systemd-networkd.md#wired-adapter-using-dhcp) for the `extern0` interface.
- Apply a [static IP configuration](Systemd-networkd.md#wired-adapter-using-a-static-ip) for the `intern0` interface.

See [systemd-networkd#Configuration](Systemd-networkd.md#configuration) for configuration details and an overview of the available options. Run `networkctl reload` to apply the configuration changes.

### ADSL connection/PPPoE

Using [ppp](Ppp.md), we can connect an ADSL modem to the `extern0` interface of the firewall and have Arch manage the connection. Make sure to put the modem in *bridged* mode though (either half-bridge or RFC1483), otherwise, the modem will act as a router too. [Install](Help/Reading.md#installation-of-packages) the [ppp](https://archlinux.org/packages/?name=ppp) package.

It should be noted that if you use only PPPoE to connect to the internet (i.e. you do not have another WAN port, except for the one that connects to your modem) you do not need to set up the `extern0-profile` as the external pseudo-interface will be ppp0.

#### PPPoE configuration

You can use netctl to setup the PPPoE connection. To get started, do

```
# cp /etc/netctl/examples/pppoe /etc/netctl/
```

and start editing. For the interface configuration, choose the interface that connects to the modem. If you only connect to the internet through PPPoE, this will probably be `extern0`. Fill in the rest of the fields with your ISP information. See the PPPoE section in the [netctl.profile(5)](https://man.archlinux.org/man/netctl.profile.5) man page for more information on the fields.

## DNS and DHCP

The following comparison table lists the available DHCP servers and their features:

| Server | DHCPv4 | DHCPv6 | IPv6 Router Advertisement | GUI | Interfaces | Storage backend(s) | Note |
|---|---|---|---|---|---|---|---|
| [dhcpd](Dhcpd.md) | Yes | Yes | No | [Glass-ISC-DHCP](https://github.com/Akkadius/glass-isc-dhcp) | ? | File | [Unmaintained since 2022](https://www.isc.org/blogs/isc-dhcp-eol/). Superseded by Kea. |
| [dnsmasq](Dnsmasq.md) | Yes | Yes | Yes | No | D-Bus | File | Also DNS, PXE and TFTP. |
| [Kea](Kea.md) | Yes | Yes | [No](https://gitlab.isc.org/isc-projects/kea/-/issues/879) | [Stork](https://github.com/isc-projects/stork) | REST, RADIUS, NETCONF | File, MySQL, PostgreSQL, Cassandra | Also DNS. Supersedes dhcpd. |
| [pi-hole-ftl](https://aur.archlinux.org/packages/pi-hole-ftl/) (AUR) | Yes | Yes | Yes | [Pi-hole#FTL Integrated Web interface](Pi-hole.md) | ? | SQLite | Component of the [Pi-hole](Pi-hole.md) project. Fork of dnsmasq. |
| [systemd-networkd](Systemd-networkd.md) | Yes | [No](https://github.com/systemd/systemd/issues/16039) | Yes | No | D-Bus | File | Installed with systemd. |

A comparison of available DNS servers can be found in [Domain name resolution#DNS servers](Domain_name_resolution.md#dns-servers).

### dnsmasq

To use [dnsmasq](Dnsmasq.md) as DNS server, and optionally DHCP server, for the LAN, [install](Help/Reading.md#installation-of-packages) the [dnsmasq](https://archlinux.org/packages/?name=dnsmasq) package.

The default configuration already enables its DNS server, see [dnsmasq#Configuration](Dnsmasq.md#configuration) for options.

For this router example, dnsmasq can to be configured to be a DHCP server with a configuration similar to the following:

`/etc/dnsmasq.conf`
```
# make dnsmasq listen for requests only on intern0 (our LAN)
interface=intern0
# optionally disable the DHCP functionality of dnsmasq and use systemd-networkd instead
#no-dhcp-interface=intern0

# add a domain to simple hostnames in /etc/hosts
expand-hosts
# allow fully qualified domain names for DHCP hosts (needed when "expand-hosts" is used)
local=/home.arpa/
domain=home.arpa

# defines a DHCP-range for the LAN:
# from 10.0.0.2 to .255 with a subnet mask of 255.255.255.0 and a
# DHCP lease of 1 hour (change to your own preferences)
dhcp-range=10.0.0.2,10.0.0.255,255.255.255.0,1h
```

See [dnsmasq#DHCP server](Dnsmasq.md#dhcp-server) for other options. For example, you can also add "static" DHCP leases, i.e. assign an IP-address to the MAC-address of a computer on the LAN. This way, whenever the computer requests a new lease, it will get the same IP. That is very useful for network servers with a DNS record. You can also deny certain MACs from obtaining an IP.

Now [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) the `dnsmasq.service`.

### systemd-networkd

To use [systemd-networkd](Systemd-networkd.md) instead of [dnsmasq](Dnsmasq.md) as DHCP server, add a `[DHCPServer]` section to the configuration file for the `intern0` interface. See [systemd-networkd#DHCP server](Systemd-networkd.md#dhcp-server) for the available options.

To make *systemd-resolved* answer DNS requests on the routers interfaces, their addresses have to be added as described in [systemd-resolved#Additional listening interfaces](Systemd-resolved.md#additional-listening-interfaces).

## Connection sharing

Time to tie the two network interfaces together.

### Manual

First of all, we need to allow packets to hop from one network interface to the other. For this, one needs to have packet forwarding enabled in kernel via [sysctl(8)](https://man.archlinux.org/man/sysctl.8). See [Internet sharing#Enable packet forwarding](Internet_sharing.md#enable-packet-forwarding) for details.

Assuming `net.**forwarding` is set correctly (i.e. is `1`), packets still need to be properly sent and received. Hence, it is necessary to translate the IP addresses between the outward facing network and the subnet used locally. The technique is called *masquerading* . We also need two forwarding rules to keep connections going and enable LAN to WAN forwarding. For this task, we are going to use [iptables](Iptables.md).

Refer to the section [Internet sharing#Enable NAT](Internet_sharing.md#enable-nat) for how to masquerade the `extern0` interface and packages from `intern0` to `extern0`. Afterwards persist the newly added rules via `iptables-save -f /etc/iptables/iptables.rules`, see [iptables#Configuration and usage](Iptables.md#configuration-and-usage) for details.

[Start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `iptables.service`. The router should now be fully functional and route your traffic. Since it is facing the public Internet, it makes sense to additionally secure it using a [Simple stateful firewall](Simple_stateful_firewall.md).

### With systemd-networkd

Amend or create the previously discussed network configuration for `intern0` to include the `IPMasquerade=ipv4` option in the `[Network]` section. This configuration will implicitly enable packet forwarding on all interfaces, see [systemd.network(5)](https://man.archlinux.org/man/systemd.network.5). See [systemd-networkd#DHCP server](Systemd-networkd.md#dhcp-server) for an example configuration.

### Connection sharing with shorewall

See [Shorewall](Iptables.md#front-ends) for a detailed configuration guide.

## IPv6 tips

> **This article or section is a candidate for merging with [IPv6](IPv6.md).** **Notes:** Merge into the main article, the topic is not specific to *router configuration*. The wording should be probably changed along the way. (Discuss in [Talk:Router](https://wiki.archlinux.org/title/Talk:Router))

Useful reading: [IPv6](IPv6.md) and the [wikipedia:IPv6](https://en.wikipedia.org/wiki/IPv6).

### Unique Local Addresses

You can use your router in IPv6 mode even if you do not have an IPv6 address from your ISP. Unless you disable IPv6, all interfaces should have been assigned a unique `fe80::/10` address.

For internal networking the block `fc00::/7` has been reserved. These addresses are guaranteed to be unique and non-routable from the open Internet. Addresses that belong to the `fc00::/7` block are called [Unique Local Addresses](https://en.wikipedia.org/wiki/Unique_local_address). To get started [generate a ULA /64 blocks](https://www.unique-local-ipv6.com/) to use in your network. An algorithm is described at, for example, [RFC 4193 section 3.2.2](https://tools.ietf.org/html/rfc4193#section-3.2.2). For this example we will use `fd00:aaaa:bbbb:cccc::/64`. Firstly, we must assign a static IPv6 on the internal interface. Modify the `intern0-profile` we created above to include the following line:

```
 Address6=('fd00:aaaa:bbbb:cccc::1/64')
```

This will add the ULA to the internal interface. As far as the router goes, this is all you need to configure.

### Global Unicast Addresses

If your ISP or WAN network can access the IPv6 Internet, you can additionally assign global link addresses to your router and propagate them through [SLAAC](Router.md#router-advertisement-and-stateless-autoconfiguration-slaac) to your internal network. The global unicast prefix is usually either *static* or provided through *prefix delegation*.

#### Static IPv6 prefix

If your ISP has provided you with a static prefix, then edit `/etc/netctl/extern0-profile` and simply add the IPv6 and the IPv6 prefix (usually /64) you have been provided

```
 Address6=('2002:1:2:3:4:5:6:7/64')
```

You can use this in addition to the ULA address described above.

#### Acquiring IPv6 prefix via DHCPv6-PD

If your ISP handles IPv6 via prefix delegation, then you can follow the instructions in the [IPv6#Prefix delegation (DHCPv6-PD)](IPv6.md#prefix-delegation-dhcpv6-pd) on how to properly configure your router. Following the conventions of this article, the WAN interface is `extern0` (or `ppp0` if you are connecting through PPPoE) and the LAN interface is `intern0`.

### Router Advertisement and Stateless Autoconfiguration (SLAAC)

To properly hand out IPv6s to the network clients, we will need to use an advertising daemon. Follow the details of the [main IPv6 article](IPv6.md#for-gateways) on how to set up `radvd`. According to this guide's convention, the LAN-facing interface is `intern0`. You can either advertise all prefixes or choose which prefixes will be assigned to the local network.

## Optional additions

### UPnP

> **This article or section needs expansion.** **Reason:** Mention the alternative port forwarding protocol [NAT-PMP](https://en.wikipedia.org/wiki/NAT_Port_Mapping_Protocol), that is supported by [miniupnpd](https://archlinux.org/packages/?name=miniupnpd). (Discuss in [Talk:Router](https://wiki.archlinux.org/title/Talk:Router))

The above configuration of shorewall does not include [UPnP](https://en.wikipedia.org/wiki/UPnP) support. Use of UPnP is discouraged as it may make the gateway vulnerable to attacks from within the LAN. However, some applications require this to function correctly.

To enable UPnP on your router, you need to install an UPnP [Internet Gateway Device (IGD) protocol](https://en.wikipedia.org/wiki/Internet_Gateway_Device_Protocol) daemon. To get it, [install](Help/Reading.md#installation-of-packages) the [miniupnpd](https://archlinux.org/packages/?name=miniupnpd) package.

Read the [Shorewall guide on UPnP](https://shorewall.org/UPnP.html) for more information.

### Remote administration

[OpenSSH](OpenSSH.md) can be used to administer your router remotely. This is useful for running it in headless mode (no monitor or input devices).

### Caching web proxy

See [Squid](Squid.md) for the setup of a web proxy to speed up browsing and/or adding an extra layer of security.

### Time server

To use the router as a time server, see [System time#Time synchronization](System_time.md#time-synchronization) for available Network Time Protocol (NTP) server implementations.

Then, configure shorewall or iptables to allow NTP traffic in and out.

### Content filtering

Install and configure [Privoxy](Privoxy.md) if you need a content filtering solution.

### Traffic shaping

Traffic shaping is very useful, especially when you are not the only one on the LAN. The idea is to assign a priority to different types of traffic. Interactive traffic (ssh, online gaming) probably needs the highest priority, while P2P traffic can do with the lowest. Then there is everything in between.

#### Traffic shaping with shorewall

See [Shorewall#Traffic shaping](Iptables.md).

## See also

- [Simple stateful firewall](Simple_stateful_firewall.md)
- [Internet sharing](Internet_sharing.md)
- [Router Security](https://routersecurity.org/)
