---
title: "openresolv"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Openresolv"
license: "GFDL-1.3-or-later"
aliases: ["Resolvconf"]
categories: ["Domain Name System"]
revision: 811820
updated: "2024-07-03"
---

# openresolv

**Related articles**

- [systemd-resolvconf](Systemd-resolved.md#automatically)

[openresolv](https://roy.marples.name/projects/openresolv) is a [resolvconf](https://en.wikipedia.org/wiki/resolvconf) implementation, i.e. a [resolv.conf](Domain_name_resolution.md) management framework.

Although openresolv is most known for allowing multiple applications to modify `/etc/resolv.conf`, it is currently the only standard way to implement:

- dynamic control of a DNS resolver (other than glibc),
- dynamic [conditional forwarding](Domain_name_resolution.md#conditional-forwarding).

> **Tip:** An alternative implementation is [systemd-resolvconf](Systemd-resolved.md#automatically), but it can only be used with [systemd-resolved](Systemd-resolved.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [openresolv](https://archlinux.org/packages/?name=openresolv) package.

## Usage

openresolv provides [resolvconf(8)](https://man.archlinux.org/man/resolvconf.8) and is configured in `/etc/resolvconf.conf`. See [resolvconf.conf(5)](https://man.archlinux.org/man/resolvconf.conf.5) for supported options.

Running `resolvconf -u` will generate `/etc/resolv.conf`.

> **This article or section needs expansion.** **Reason:** Provide common usage examples. (Discuss in [Talk:Openresolv](https://wiki.archlinux.org/title/Talk:Openresolv))

## Users

[DHCP](Network_configuration.md#network-managers) clients:

- [dhcpcd](Dhcpcd.md) has a hook which uses *resolvconf* if it is installed.
- [iwd#Enable built-in network configuration](Iwd.md#enable-built-in-network-configuration)

[Network managers](Network_configuration.md#network-managers):

- [netctl](Netctl.md) (used by default)
- [NetworkManager#Use openresolv](NetworkManager/configuration.md#use-openresolv) (limited to a single interface)

[VPN](Category/Virtual_Private_Network.md) clients:

- [OpenConnect](OpenConnect.md)
- [OpenVPN#DNS](OpenVPN.md#dns)
- [strongSwan](StrongSwan.md)
- [WireGuard](WireGuard.md)

## Subscribers

openresolv can be configured to pass name servers and search domains to DNS resolvers. The supported resolvers are:

- [BIND](BIND.md)
- [dnsmasq#openresolv](Dnsmasq.md#openresolv)
- [pdnsd](Pdnsd.md)
- [powerdns-recursor](https://archlinux.org/packages/?name=powerdns-recursor)
- [Unbound](Unbound.md)

See the [official documentation](https://roy.marples.name/projects/openresolv/configuration/) for instructions.

## Tips and tricks

### Defining multiple values for options

The man page does not mention it, but to define multiple values, for options that support it (e.g. `name_servers`, `resolv_conf_options` etc.) in `/etc/resolvconf.conf`, you need to write them space separated inside quotes. E.g.:

`/etc/resolvconf.conf`
```
resolv_conf_options="edns0 single-request"
name_servers="192.168.35.1 fd7b:d0bd:7a6e::1"
```
