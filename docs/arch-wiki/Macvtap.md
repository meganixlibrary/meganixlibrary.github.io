---
title: "Macvtap"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Macvtap"
license: "GFDL-1.3-or-later"
categories: ["Networking"]
revision: 839864
updated: "2025-07-02"
---

# Macvtap

**Related articles**

- [Network bridge](Network_bridge.md)
- [Libvirt#Networking](Libvirt/management.md#networking)

A [macvtap](https://en.wikipedia.org/wiki/MacVTap) device is a newer device driver that enables [Network bridge](Network_bridge.md)-like networking, but with a much simpler set up process. This is most useful for virtualization. For most purposes, the only disadvantage compared to a network bridge is that the host will not be able to communicate with the guests via this network.

## Setting up a macvtap network

Create a macvtap interface `macvtap0` that is bridged to `eth0` with these commands:

```
# ip link add link eth0 name macvtap0 type macvtap
# ip link set macvtap0 up
```

## Troubleshooting

### Guest virtual machine can reach outside network, but cannot reach host

See [\[1\]](https://wiki.libvirt.org/TroubleshootMacvtapHostFail.html#less-painful-solution) for solution.

## See also

- [Linux Virtualization Wiki entry on macvtap](https://virt.kernelnewbies.org/MacVTap)
