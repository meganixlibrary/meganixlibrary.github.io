---
title: "Bridge with netctl"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bridge_with_netctl"
license: "GFDL-1.3-or-later"
categories: ["Network managers"]
revision: 819558
updated: "2024-10-24"
---

# Bridge with netctl

**Related articles**

- [Network bridge](Network_bridge.md)
- [netctl](Netctl.md)

> **This article or section is a candidate for merging with [Network bridge](Network_bridge.md).** **Notes:** I suggest to move the netctl-specific parts of this article into a subsection of "Network bridge" (Discuss in [Talk:Bridge with netctl](https://wiki.archlinux.org/title/Talk:Bridge_with_netctl))

Make sure [netctl](Netctl.md) is installed.

Copy `/etc/netctl/examples/bridge` to `/etc/netctl/bridge`.

In this example, we create a bridge called `br0` which has real Ethernet adapter `eth0` and (optionally) a tap device `tap0` connected to it. Of course, edit `br0`, `eth0` and `tap0` to your needs.

`/etc/netctl/bridge`
```
Description="Example Bridge connection"
Interface=br0
Connection=bridge
BindsToInterfaces=(eth0 tap0)
IP=dhcp
```

This example creates a statically assigned bridge called `br0` which has real Ethernet adapter `eth0` connected to it. Edit `Interface`, `BindsToInterfaces`, `MACAddress`, `Address`, and `Gateway` according to your needs.

`/etc/netctl/bridge`
```
Description="Example Bridge connection"
Interface=br0
Connection=bridge
BindsToInterfaces=(eth0)
MACAddress='12:34:56:78:90'
IP=static
Address='192.168.10.20/24'
Gateway='192.168.10.200'
## Ignore (R)STP and immediately activate the bridge
SkipForwardingDelay=yes
```

> **Tip:** If you are using static IP, see [netctl(1)](https://man.archlinux.org/man/netctl.1), and also edit `/etc/resolv.conf` if necessary.

You can bridge any combination of network devices editing `BindsToInterfaces` option.

If any of the bridged devices (e.g. `eth0`, `tap0`) had [dhcpcd](Dhcpcd.md) enabled, [stop and disable](Systemd.md#using-units) the `dhcpcd@eth0.service` daemon. Or set `IP=no` to the netctl profiles.

Finally, [start and enable](Netctl.md#starting-a-profile) your `/etc/netctl/bridge`.
