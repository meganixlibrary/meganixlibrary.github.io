---
title: "QEMU: Networking"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Networking"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Networking

The performance of virtual networking should be better with tap devices and bridges than with user-mode networking or vde because tap devices and bridges are implemented in-kernel.

In addition, networking performance can be improved by assigning virtual machines a [virtio](https://wiki.libvirt.org/page/Virtio) network device rather than the default emulation of an e1000 NIC. See [#Using virtio drivers](using-virtio-drivers.md) for more information.

## Link-level address caveat

By giving the `-net nic` argument to QEMU, it will, by default, assign a virtual machine a network interface with the link-level address `52:54:00:12:34:56`. However, when using bridged networking with multiple virtual machines, it is essential that each virtual machine has a unique link-level (MAC) address on the virtual machine side of the tap device. Otherwise, the bridge will not work correctly, because it will receive packets from multiple sources that have the same link-level address. This problem occurs even if the tap devices themselves have unique link-level addresses because the source link-level address is not rewritten as packets pass through the tap device.

Make sure that each virtual machine has a unique link-level address, but it should always start with `52:54:`. Use the following option, replace *X* with arbitrary hexadecimal digit:

```
$ qemu-system-x86_64 -net nic,macaddr=52:54:XX:XX:XX:XX -net vde disk_image
```

Generating unique link-level addresses can be done in several ways:

- Manually specify unique link-level address for each NIC. The benefit is that the DHCP server will assign the same IP address each time the virtual machine is run, but it is unusable for large number of virtual machines.
- Generate random link-level address each time the virtual machine is run. Practically zero probability of collisions, but the downside is that the DHCP server will assign a different IP address each time. You can use the following command in a script to generate random link-level address in a `macaddr` variable:

```
printf -v macaddr "52:54:%02x:%02x:%02x:%02x" $(( $RANDOM & 0xff)) $(( $RANDOM & 0xff )) $(( $RANDOM & 0xff)) $(( $RANDOM & 0xff ))
qemu-system-x86_64 -net nic,macaddr="$macaddr" -net vde disk_image
```

- Use the following script `qemu-mac-hasher.py` to generate the link-level address from the virtual machine name using a hashing function. Given that the names of virtual machines are unique, this method combines the benefits of the aforementioned methods: it generates the same link-level address each time the script is run, yet it preserves the practically zero probability of collisions.

`qemu-mac-hasher.py`
```
#!/usr/bin/env python
# usage: qemu-mac-hasher.py <VMName>

import sys
import zlib

crc = str(hex(zlib.crc32(sys.argv[1].encode("utf-8")))).replace("x", "")[-8:]
print("52:54:%s%s:%s%s:%s%s:%s%s" % tuple(crc))
```

In a script, you can use for example:

```
vm_name="VM Name"
qemu-system-x86_64 -name "$vm_name" -net nic,macaddr=$(qemu-mac-hasher.py "$vm_name") -net vde disk_image
```

## User-mode networking

### SLIRP

By default, without any `-netdev` arguments, QEMU will use [SLIRP-based](https://wiki.qemu.org/Documentation/Networking#User_Networking_%28SLIRP%29) user-mode networking with a built-in DHCP server. Your virtual machines will be assigned an IP address when they run their DHCP client, and they will be able to access the physical host's network through IP masquerading done by QEMU.

> **Note:** ICMPv6 will not work, as support for it is not implemented: `Slirp: external icmpv6 not supported yet`. [Pinging](../Network_configuration.md#ping) an IPv6 address will not work.

This default configuration allows your virtual machines to easily access the Internet, provided that the host is connected to it, but the virtual machines will not be directly visible on the external network, nor will virtual machines be able to talk to each other if you start up more than one concurrently.

QEMU's user-mode networking can offer more capabilities such as built-in TFTP or SMB servers, redirecting host ports to the guest (for example to allow SSH connections to the guest) or attaching guests to VLANs so that they can talk to each other. See the QEMU documentation on the `-net user` flag for more details.

However, SLIRP-based user-mode networking has limitations in both utility and performance. More advanced network configurations require the use of tap devices or other methods.

> **Tip:**
> - To use the virtio driver with user-mode networking, the option is: `-nic user,model=virtio-net-pci`.
> - You can isolate user-mode networking from the host and the outside world by adding `restrict=y`, for example: `-net user,restrict=y`

### passt

Users can choose to use [passt-based](https://passt.top/passt/about/) user-mode networking. passt has several advantages over SLIRP such as better performance, full IPv6 support (including ICMPv6), better security, and more control.

To get started, install [passt](https://archlinux.org/packages/?name=passt). There are two ways to launch it: Either via socket-based communication or via shared vhost-user. The latter method has better performance.

For the socket-based way, first launch `passt`:

```
$ passt -f
```

Then, for your QEMU command, add these parameters:

```
-device virtio-net-pci,netdev=s
-netdev stream,id=s,server=off,addr.type=unix,addr.path=/tmp/passt_1.socket
```

For the vhost-user way, launch `passt` with `--vhost-user`

```
$ passt -f --vhost-user
```

Then, for your QEMU command, add these parameters:

```
-m 4G
-chardev socket,id=chr0,path=/tmp/passt_1.socket
-netdev vhost-user,id=netdev0,chardev=chr0
-device virtio-net,netdev=netdev0
-object memory-backend-memfd,id=memfd0,share=on,size=4G
-numa node,memdev=memfd0
```

Notice the memory sizes of `-m 4G` and `size=4G` have to match exactly.

## Tap networking with QEMU

[Tap devices](https://en.wikipedia.org/wiki/TUN/TAP) are a Linux kernel feature that allows you to create virtual network interfaces that appear as real network interfaces. Packets sent to a tap interface are delivered to a userspace program, such as QEMU, that has bound itself to the interface.

QEMU can use tap networking for a virtual machine so that packets sent to the tap interface will be sent to the virtual machine and appear as coming from a network interface (usually an Ethernet interface) in the virtual machine. Conversely, everything that the virtual machine sends through its network interface will appear on the tap interface.

Tap devices are supported by the Linux bridge drivers, so it is possible to bridge together tap devices with each other and possibly with other host interfaces such as `eth0`. This is desirable if you want your virtual machines to be able to talk to each other, or if you want other machines on your LAN to be able to talk to the virtual machines.

> **Warning:** If you bridge together tap device and some host interface, such as `eth0`, your virtual machines will appear directly on the external network, which will expose them to possible attack. Depending on what resources your virtual machines have access to, you may need to take all the [precautions](../Category/Firewalls.md) you normally would take in securing a computer to secure your virtual machines. If the risk is too great, virtual machines have little resources or you set up multiple virtual machines, a better solution might be to use [host-only networking](networking.md#host-only-networking) and set up NAT. In this case you only need one firewall on the host instead of multiple firewalls for each guest.

As indicated in the user-mode networking section, tap devices offer higher networking performance than user-mode. If the guest OS supports virtio network driver, then the networking performance will be increased considerably as well. Supposing the use of the tap0 device, that the virtio driver is used on the guest, and that no scripts are used to help start/stop networking, next is part of the qemu command one should see:

```
-device virtio-net,netdev=network0 -netdev tap,id=network0,ifname=tap0,script=no,downscript=no
```

But if already using a tap device with virtio networking driver, one can even boost the networking performance by enabling vhost, like:

```
-device virtio-net,netdev=network0 -netdev tap,id=network0,ifname=tap0,script=no,downscript=no,vhost=on
```

See [\[4\]](https://web.archive.org/web/20160222161955/http://www.linux-kvm.com:80/content/how-maximize-virtio-net-performance-vhost-net) for more information.

### Host-only networking

If the bridge is given an IP address and traffic destined for it is allowed, but no real interface (e.g. `eth0`) is connected to the bridge, then the virtual machines will be able to talk to each other and the host system. However, they will not be able to talk to anything on the external network, provided that you do not set up IP masquerading on the physical host. This configuration is called *host-only networking* by other virtualization software such as [VirtualBox](../VirtualBox.md).

> **Tip:**
> - If you want to set up IP masquerading, e.g. NAT for virtual machines, see the [Internet sharing#Enable NAT](../Internet_sharing.md#enable-nat) page.
> - See [Network bridge](../Network_bridge.md) for information on creating bridge.
> - You may want to have a DHCP server running on the bridge interface to service the virtual network. For example, to use the `172.20.0.1/16` subnet with [dnsmasq](../Dnsmasq.md) as the DHCP server:
> ```
> # ip addr add 172.20.0.1/16 dev br0
> # ip link set br0 up
> # dnsmasq -C /dev/null --interface=br0 --bind-interfaces --dhcp-range=172.20.0.2,172.20.255.254
> ```

### Internal networking

If you do not give the bridge an IP address, then the virtual machines will be able to talk to each other, but not to the physical host or to the outside network. This configuration is called *internal networking* by other virtualization software such as [VirtualBox](../VirtualBox.md). You will need to either assign static IP addresses to the virtual machines or run a DHCP server on one of them.

### Bridged networking using qemu-bridge-helper

This method does not require a start-up script and readily accommodates multiple taps and multiple bridges. It uses `/usr/lib/qemu/qemu-bridge-helper` binary, which allows creating tap devices on an existing bridge.

> **Tip:**
> - See [Network bridge](../Network_bridge.md) for information on creating bridge.
> - See <https://wiki.qemu.org/Features/HelperNetworking> for more information on QEMU's network helper.

First, create a configuration file containing the names of all bridges to be used by QEMU:

`/etc/qemu/bridge.conf`
```
allow br0
allow br1
...
```

Make sure `/etc/qemu/` has `755` [permissions](../File_permissions_and_attributes.md). [QEMU issues](https://gitlab.com/qemu-project/qemu/-/issues/515) and [GNS3 issues](https://www.gns3.com/community/discussions/gns3-cannot-work-with-qemu) may arise if this is not the case.

Now start the virtual machine; the most basic usage to run QEMU with the default network helper and default bridge `br0`:

```
$ qemu-system-x86_64 -nic bridge [...]
```

Using the bridge `br1` and the virtio driver:

```
$ qemu-system-x86_64 -nic bridge,br=br1,model=virtio-net-pci [...]
```

### Advanced network configuration

If you need more control over your virtual machine's networking or you have very specific needs that are not covered in the previous sections, see [QEMU/Advanced networking](Advanced_networking.md).

## Shorthand configuration

If you are using QEMU with various networking options a lot, you probably have created a lot of `-netdev` and `-device` argument pairs, which gets quite repetitive. You can instead use the `-nic` argument to combine `-netdev` and `-device` together, so that, for example, these arguments:

```
-netdev tap,id=network0,ifname=tap0,script=no,downscript=no,vhost=on -device virtio-net-pci,netdev=network0
```

become:

```
-nic tap,script=no,downscript=no,vhost=on,model=virtio-net-pci
```

Notice the lack of network IDs, and that the device was created with `model=`. The first half of the `-nic` parameters are `-netdev` parameters, whereas the second half (after `model=`) are related with the device. The same parameters (for example, `smb=`) are used. To completely disable the networking use `-nic none`.

See [QEMU networking documentation](https://qemu.weilnetz.de/doc/6.0/system/net.html) for more information on parameters you can use.
