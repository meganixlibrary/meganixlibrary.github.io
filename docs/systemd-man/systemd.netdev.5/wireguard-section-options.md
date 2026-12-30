---
title: "systemd.netdev(5): [WireGuard] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BWireGuard%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [WireGuard] Section Options

The [WireGuard] section accepts the following keys:

## `PrivateKey=`

The Base64 encoded private key for the interface. It can be generated using the `wg genkey` command (see [wg(8)](https://man7.org/linux/man-pages/man8/wg.8.html)). Specially, if the specified key is prefixed with `@`, it is interpreted as the name of the credential from which the actual key shall be read. [systemd-networkd.service(8)](../systemd-networkd.service.8.md) automatically imports credentials matching `network.wireguard.*`. For more details on credentials, refer to [systemd.exec(5)](../systemd.exec.5.md). A private key is mandatory to use WireGuard. If not set, the credential `network.wireguard.private.netdev` is used if exists. I.e. for `50-foobar.netdev`, `network.wireguard.private.50-foobar` is tried.

Note that because this information is secret, it is strongly recommended to use an (encrypted) credential. Alternatively, you may want to set the permissions of the .netdev file to be owned by `root:systemd-network` with a `0640` file mode.

Added in version 237.

## `PrivateKeyFile=`

Takes an absolute path to a file which contains the Base64 encoded private key for the interface. When this option is specified, then `PrivateKey=` is ignored. Note that the file must be readable by the user `systemd-network`, so it should be, e.g., owned by `root:systemd-network` with a `0640` file mode. If the path refers to an `AF_UNIX` stream socket in the file system a connection is made to it and the key read from it.

Added in version 242.

## `ListenPort=`

Sets UDP port for listening. Takes either value between 1 and 65535 or `auto`. If `auto` is specified, the port is automatically generated based on interface name. Defaults to `auto`.

Added in version 237.

## `FirewallMark=`

Sets a firewall mark on outgoing WireGuard packets from this interface. Takes a number between 1 and 4294967295.

Added in version 243.

## `RouteTable=`

The table identifier for the routes to the addresses specified in the `AllowedIPs=`. Takes a negative boolean value, one of the predefined names `default`, `main`, and `local`, names defined in `RouteTable=` in [networkd.conf(5)](../networkd.conf.5.md), or a number in the range 1…4294967295. When `off` the routes to the addresses specified in the `AllowedIPs=` setting will not be configured. Defaults to false. This setting will be ignored when the same setting is specified in the [WireGuardPeer] section.

Added in version 250.

## `RouteMetric=`

The priority of the routes to the addresses specified in the `AllowedIPs=`. Takes an integer in the range 0…4294967295. Defaults to 0 for IPv4 addresses, and 1024 for IPv6 addresses. This setting will be ignored when the same setting is specified in the [WireGuardPeer] section.

Added in version 250.
