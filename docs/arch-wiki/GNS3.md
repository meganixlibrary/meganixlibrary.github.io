---
title: "GNS3"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNS3"
license: "GFDL-1.3-or-later"
categories: ["Networking", "Simulation"]
revision: 886917
updated: "2026-10-05"
---

# GNS3

**Related articles**

- [Packet Tracer](Packet_Tracer.md)

[Graphical Network Simulator 3](https://en.wikipedia.org/wiki/Graphical_Network_Simulator-3) (shortened to GNS3) is a network software emulator first released in 2008. It allows the combination of virtual and real devices, and is used to simulate complex networks.

GNS3 can incorporate [virtual machines](Category/Hypervisors.md), [Linux Containers](Linux_Containers.md), and emulated network hardware into its topologies, and can connect the simulated network to physical devices.

See the [official documentation](https://www.gns3.com/docs/) for more information.

## Installation

### Local

[Install](Help/Reading.md#installation-of-packages) [gns3-gui](https://aur.archlinux.org/packages/gns3-gui/) (AUR) and [gns3-server](https://aur.archlinux.org/packages/gns3-server/) (AUR) packages to run the GNS3 locally. Local installation, as opposed to running the official GNS3 virtual machine, could be used to increase performance, as a result of eliminating overhead from the hypervisor.

[Enable/start](Help/Reading.md#control-of-systemd-units) the `gns3-server@user` service, where *user* is the username for the user-level account on which GNS3 will be run.

[libvirt](Libvirt.md) can be used to create the end devices "Cloud" (providing a virtual WAN interface, isolating the tested network from the other devices in the main network) and NAT. To make *libvirt* work correctly, GNS3 needs [dnsmasq](Dnsmasq.md) and [ubridge](https://aur.archlinux.org/packages/ubridge/) (AUR). Install them and ensure the *libvirtd* daemon is running before using GNS3 with Cloud and NAT end devices.

Install [virtualbox](https://archlinux.org/packages/?name=virtualbox) and [virtualbox-sdk](https://archlinux.org/packages/?name=virtualbox-sdk) to use VirtualBox machines in a topology.

Install [Wireshark](Wireshark.md) to sniff packets from the links between devices of a virtual topology.

### The official virtual machine

The official GNS3 virtual machine, which is [Ubuntu](https://en.wikipedia.org/wiki/Ubuntu) with GNS3 preinstalled, could be used as an alternative to local installation. Go to [GNS3 Github](https://github.com/GNS3/gns3-gui/releases) and download the VirtualBox version of the GNS3 virtual machine with the exact same version number as your GNS3 version. Unzip and import the virtual machine in VirtualBox.

To create a network connection between the GNS3 virtual machine and the host OS, a host-only network must be configured. In *File > Host Network Manager*, set up a host-only network. In most cases, it will be called `vboxnet0` or similar. Note the IP address dedicated to the interface in the GUI. For some reason, VirtualBox does not assign the IP to the interface, nor does it enable it. Therefore, this must be performed manually in the terminal. See [Network configuration#Routing table](Network_configuration.md#routing-table) for more information on assigning IP addresses.

```
# ip addr add IP_address/subnet_mask dev vboxnet0
# ip link set dev vboxnet0 up
```

Launch the GNS3 startup wizard, select the GNS3 virtual machine, and it should be able to start the virtual machine.

## VPCS

[Virtual PC Simulator](https://docs.gns3.com/docs/emulators/vpcs/) (VPCS) is a small program (it consumes 2MB of RAM per instance), which allows you to simulate a lightweight PC supporting basic networking things like setting the IP address (statically or by DHCP), and a few simple network commands like *arp*, *ping* and *traceroute*.

VPCS is not a virtual machine by any means, so you can not add any additional features or services into it.

> **Note:**
> - VPCS is [deprecated](https://www.youtube.com/watch?v=SWCZWqCNB5k&t=533s). Consider using Linux containers (e.g. [Docker](Docker.md), [LXC](Linux_Containers.md) or [systemd-nspawn](Systemd-nspawn.md)) or [virtual machines](Category/Virtualization.md) instead. See also [pacstrap](https://wiki.archlinux.org/title/Pacstrap).
> - VPCS network stack implementation is [limited](https://docs.gns3.com/docs/emulators/vpcs/#limitations), and you will see bugs. For example, VPCS [crashes](https://github.com/GNS3/vpcs/issues/38) when dealing with fragmented packets.
> - Other glitches can include strange slowness on typing.

[Install](Help/Reading.md#installation-of-packages) the [vpcs](https://aur.archlinux.org/packages/vpcs/) (AUR) package to use VPCS.

## Dynamips

[Dynamips](https://en.wikipedia.org/wiki/Dynamips) is an emulator of old (End-of-Life) Cisco 7200, 3700, 3600, 2600 and 1700 series routers.

[Packet over SONET/SDH](https://en.wikipedia.org/wiki/Packet_over_SONET/SDH) (POS) is the only technology, which can not be simulated with IOL or IOSv. To work with POS you need to use the *c7200* platform along with the [PA-POS-OC3](https://www.cisco.com/c/en/us/td/docs/interfaces_modules/port_adapters/install_upgrade/pos/pa-pos-oc3_install_config/paposoc3/3577over.html) port adapter module.

> **Note:** Despite [Dynamips](https://github.com/GNS3/dynamips) receiving some attention from the community, it is a [dying product](https://www.youtube.com/watch?v=SWCZWqCNB5k&t=286s). Consider using IOL or IOSv instead.

[Install](Help/Reading.md#installation-of-packages) the [dynamips](https://aur.archlinux.org/packages/dynamips/) (AUR) package to use Dynamips.

## Troubleshooting

### GNS3 virtual machine is not on the same network as the local server

The following warning may be encountered:

```
The GNS3 VM (IP 192.168.56.101, NETWORK 192.168.56.0/24) is not on the same network as the local server (IP 127.0.0.1, NETWORK 127.0.0.0/8), please make sure the local server binding is in the same network as the GNS3 VM
```

To fix this, go to the *Edit > Preferences > Server > Host Binding* drop-down menu, and change the binding of the local server to whichever IP address (sub-net and mask) matches the IP address listed on the Information screen in the GNS3 virtual machine. See <https://gns3.com/initiatives/gns3-vm-is-not-on-the-same-netwo>.

### virbr0 does not exist, please install libvirt

If [libvirt](https://archlinux.org/packages/?name=libvirt) is installed, but `virbr0` does not exist, that means the default network has not been started through *libvirt*, and you will not be able to setup a NAT in GNS3.

To temporarily start the default network, use *virsh*:

```
# virsh net-start default
```

And to auto-start it on reboot:

```
# virsh net-autostart default
```

### IOU images require a valid license key

In order to start IOU images you need to put a valid license in *~/.iourc*. Apparently, the key depends on your active NIC. It needs to be re-generated changing from wired to wireless connections on laptops. Unfortunately, the GNS3 GUI does not throw a meaningful error message this case. The IOU image just will not start.

### PyQt6.QtWebSockets Missing Dependency Error

Starting with version 2.2.56, GNS3 uses PyQt6. If running gns3 throws a "Please install PyQt6.QtWebSockets" error despite the package being installed, rebooting the system resolves the issue.

### Invalid authentication for compute

This error occurs when the gns3-gui tries to connect with a remote gns3-server, which doesn't have credentials in its `~/.config/GNS3/version/gns3_server.conf` file or they are misconfigured. The file should contain the following template:

`/etc/software/config.conf`
```
[Server]
host = 0.0.0.0
port = 3080
enable_http_auth = true
compute_username = username
compute_password = password
```

The `host` represents the server's IP according to the local machine, which is usually 0.0.0.0.

Make sure the `compute_username` and `compute_password` match what you have configured in the gns3-gui under the `Controller>Remote Controllers` section.
