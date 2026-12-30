---
title: "systemd-nspawn(1): Options: Networking Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Networking%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Networking Options

## `--private-network`

Disconnect networking of the container from the host. This makes all network interfaces unavailable in the container, with the exception of the loopback device and those specified with `--network-interface=` and configured with `--network-veth`. If this option is specified, the `CAP_NET_ADMIN` capability will be added to the set of capabilities the container retains. The latter may be disabled by using `--drop-capability=`. If this option is not specified (or implied by one of the options listed below), the container will have full access to the host network.

## `--network-interface=`

Assign the specified network interface to the container. Either takes a single interface name, referencing the name on the host, or a colon-separated pair of interfaces, in which case the first one references the name on the host, and the second one the name in the container. When the container terminates, the interface is moved back to the calling namespace and renamed to its original name. Note that `--network-interface=` implies `--private-network`. This option may be used more than once to add multiple network interfaces to the container.

Note that any network interface specified this way must already exist at the time the container is started. If the container shall be started automatically at boot via a `systemd-nspawn@.service` unit file instance, it might hence make sense to add a unit file drop-in to the service instance (e.g. `/etc/systemd/system/systemd-nspawn@foobar.service.d/50-network.conf`) with contents like the following:

```
[Unit]
Wants=sys-subsystem-net-devices-ens1.device
After=sys-subsystem-net-devices-ens1.device
```

This will make sure that activation of the container service will be delayed until the `ens1` network interface has shown up. This is required since hardware probing is fully asynchronous, and network interfaces might be discovered only later during the boot process, after the container would normally be started without these explicit dependencies.

Added in version 209.

## `--network-macvlan=`

Create a `macvlan` interface of the specified Ethernet network interface and add it to the container. Either takes a single interface name, referencing the name on the host, or a colon-separated pair of interfaces, in which case the first one references the name on the host, and the second one the name in the container. A `macvlan` interface is a virtual interface that adds a second MAC address to an existing physical Ethernet link. If the container interface name is not defined, the interface in the container will be named after the interface on the host, prefixed with `mv-`. Note that `--network-macvlan=` implies `--private-network`. This option may be used more than once to add multiple network interfaces to the container.

As with `--network-interface=`, the underlying Ethernet network interface must already exist at the time the container is started, and thus similar unit file drop-ins as described above might be useful.

Added in version 211.

## `--network-ipvlan=`

Create an `ipvlan` interface of the specified Ethernet network interface and add it to the container. Either takes a single interface name, referencing the name on the host, or a colon-separated pair of interfaces, in which case the first one references the name on the host, and the second one the name in the container. An `ipvlan` interface is a virtual interface, similar to a `macvlan` interface, which uses the same MAC address as the underlying interface. If the container interface name is not defined, the interface in the container will be named after the interface on the host, prefixed with `iv-`. Note that `--network-ipvlan=` implies `--private-network`. This option may be used more than once to add multiple network interfaces to the container.

As with `--network-interface=`, the underlying Ethernet network interface must already exist at the time the container is started, and thus similar unit file drop-ins as described above might be useful.

Added in version 219.

## `-n`, `--network-veth`

Create a virtual Ethernet link (`veth`) between host and container. The host side of the Ethernet link will be available as a network interface named after the container's name (as specified with `--machine=`), prefixed with `ve-`. The container side of the Ethernet link will be named `host0`. The `--network-veth` option implies `--private-network`.

Note that [systemd-networkd.service(8)](../../systemd-networkd.service.8.md) includes by default a network file `/usr/lib/systemd/network/80-container-ve.network` matching the host-side interfaces created this way, which contains settings to enable automatic address provisioning on the created virtual link via DHCP, as well as automatic IP routing onto the host's external network interfaces. It also contains `/usr/lib/systemd/network/80-container-host0.network` matching the container-side interface created this way, containing settings to enable client side address assignment via DHCP. In case `systemd-networkd` is running on both the host and inside the container, automatic IP communication from the container to the host is thus available, with further connectivity to the external network.

Note that `--network-veth` is the default if the `systemd-nspawn@.service` template unit file is used.

Note that on Linux network interface names may have a length of 15 characters at maximum, while container names may have a length up to 64 characters. As this option derives the host-side interface name from the container name the name is possibly truncated. Thus, care needs to be taken to ensure that interface names remain unique in this case, or even better container names are generally not chosen longer than 12 characters, to avoid the truncation. If the name is truncated, `systemd-nspawn` will automatically append a 4-digit hash value to the name to reduce the chance of collisions. However, the hash algorithm is not collision-free. (See [systemd.net-naming-scheme(7)](../../systemd.net-naming-scheme.7.md) for details on older naming algorithms for this interface). Alternatively, the `--network-veth-extra=` option may be used, which allows free configuration of the host-side interface name independently of the container name — but might require a bit more additional configuration in case bridging in a fashion similar to `--network-bridge=` is desired.

Added in version 209.

## `--network-veth-extra=`

Adds an additional virtual Ethernet link between host and container. Takes a colon-separated pair of host interface name and container interface name. The latter may be omitted in which case the container and host sides will be assigned the same name. This switch is independent of `--network-veth`, and — in contrast — may be used multiple times, and allows configuration of the network interface names. Note that `--network-bridge=` has no effect on interfaces created with `--network-veth-extra=`.

Added in version 228.

## `--network-bridge=`

Adds the host side of the Ethernet link created with `--network-veth` to the specified Ethernet bridge interface. Expects a valid network interface name of a bridge device as argument. Note that `--network-bridge=` implies `--network-veth`. If this option is used, the host side of the Ethernet link will use the `vb-` prefix instead of `ve-`. Regardless of the used naming prefix the same network interface name length limits imposed by Linux apply, along with the complications this creates (for details see above).

As with `--network-interface=`, the underlying bridge network interface must already exist at the time the container is started, and thus similar unit file drop-ins as described above might be useful.

Added in version 209.

## `--network-zone=`

Creates a virtual Ethernet link (`veth`) to the container and adds it to an automatically managed Ethernet bridge interface. The bridge interface is named after the passed argument, prefixed with `vz-`. The bridge interface is automatically created when the first container configured for its name is started, and is automatically removed when the last container configured for its name exits. Hence, each bridge interface configured this way exists only as long as there's at least one container referencing it running. This option is very similar to `--network-bridge=`, besides this automatic creation/removal of the bridge device.

This setting makes it easy to place multiple related containers on a common, virtual Ethernet-based broadcast domain, here called a "zone". Each container may only be part of one zone, but each zone may contain any number of containers. Each zone is referenced by its name. Names may be chosen freely (as long as they form valid network interface names when prefixed with `vz-`), and it is sufficient to pass the same name to the `--network-zone=` switch of the various concurrently running containers to join them in one zone.

Note that [systemd-networkd.service(8)](../../systemd-networkd.service.8.md) includes by default a network file `/usr/lib/systemd/network/80-container-vz.network` matching the bridge interfaces created this way, which contains settings to enable automatic address provisioning on the created virtual network via DHCP, as well as automatic IP routing onto the host's external network interfaces. Using `--network-zone=` is hence in most cases fully automatic and sufficient to connect multiple local containers in a joined broadcast domain to the host, with further connectivity to the external network.

Added in version 230.

## `--network-namespace-path=`

Takes the path to a file representing a kernel network namespace that the container shall run in. The specified path should refer to a (possibly bind-mounted) network namespace file, as exposed by the kernel below `/proc/$PID/ns/net`. This makes the container enter the given network namespace. One of the typical use cases is to give a network namespace under `/run/netns` created by [ip-netns(8)](https://man7.org/linux/man-pages/man8/ip-netns.8.html), for example, `--network-namespace-path=/run/netns/foo`. Note that this option cannot be used together with other network-related options, such as `--private-network` or `--network-interface=`.

Added in version 236.

## `-p`, `--port=`

If private networking is enabled, maps an IP port on the host onto an IP port on the container. Takes a protocol specifier (either `tcp` or `udp`), separated by a colon from a host port number in the range 1 to 65535, separated by a colon from a container port number in the range from 1 to 65535. The protocol specifier and its separating colon may be omitted, in which case `tcp` is assumed. The container port number and its colon may be omitted, in which case the same port as the host port is implied. This option is only supported if private networking is used, such as with `--network-veth`, `--network-zone=` `--network-bridge=`.

Added in version 219.
