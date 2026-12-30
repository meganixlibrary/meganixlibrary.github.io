---
title: "systemd.network(5): [DHCPServer] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BDHCPServer%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [DHCPServer] Section Options

The [DHCPServer] section contains settings for the DHCP server, if enabled via the `DHCPServer=` option described above:

## `ServerAddress=`

Specifies the server address for the DHCP server. Takes an IPv4 address with prefix length separated with a slash, e.g. `192.168.0.1/24`. Defaults to unset, and one of static IPv4 addresses configured in [Network] or [Address] section will be automatically selected. This setting may be useful when the interface on which the DHCP server is running has multiple static IPv4 addresses.

This implies `Address=` in [Network] or [Address] section with the same address and prefix length. That is,

```
[Network]
DHCPServer=yes
Address=192.168.0.1/24
Address=192.168.0.2/24
[DHCPServer]
ServerAddress=192.168.0.1/24
```

or

```
[Network]
DHCPServer=yes
[Address]
Address=192.168.0.1/24
[Address]
Address=192.168.0.2/24
[DHCPServer]
ServerAddress=192.168.0.1/24
```

are equivalent to the following:

```
[Network]
DHCPServer=yes
Address=192.168.0.2/24
[DHCPServer]
ServerAddress=192.168.0.1/24
```

Since version 255, like the `Address=` setting in [Network] or [Address] section, this also supports a null address, e.g. `0.0.0.0/24`, and an unused address will be automatically selected. For more details about the automatic address selection, see `Address=` setting in [Network] section in the above.

Added in version 249.

## `PoolOffset=`, `PoolSize=`

Configures the pool of addresses to hand out. The pool is a contiguous sequence of IP addresses in the subnet configured for the server address, which does not include the subnet nor the broadcast address. `PoolOffset=` takes the offset of the pool from the start of subnet, or zero to use the default value. `PoolSize=` takes the number of IP addresses in the pool or zero to use the default value. By default, the pool starts at the first address after the subnet address and takes up the rest of the subnet, excluding the broadcast address. If the pool includes the server address (the default), this is reserved and not handed out to clients.

Added in version 226.

## `DefaultLeaseTimeSec=`, `MaxLeaseTimeSec=`

Control the default and maximum DHCP lease time to pass to clients. These settings take time values in seconds or another common time unit, depending on the suffix. The default lease time is used for clients that did not ask for a specific lease time. If a client asks for a lease time longer than the maximum lease time, it is automatically shortened to the specified time. The default lease time defaults to 1h, the maximum lease time to 12h. Shorter lease times are beneficial if the configuration data in DHCP leases changes frequently and clients shall learn the new settings with shorter latencies. Longer lease times reduce the generated DHCP network traffic.

Added in version 226.

## `UplinkInterface=`

Specifies the name or the index of the uplink interface, or one of the special values `:none` and `:auto`. When emitting DNS, NTP, or SIP servers is enabled but no servers are specified, the servers configured in the uplink interface will be emitted. When `:auto`, the link which has a default gateway with the highest priority will be automatically selected. When `:none`, no uplink interface will be selected. Defaults to `:auto`.

Added in version 249.

## `EmitDNS=`, `DNS=`

`EmitDNS=` takes a boolean. Configures whether the DHCP leases handed out to clients shall contain DNS server information. Defaults to `yes`. The DNS servers to pass to clients may be configured with the `DNS=` option, which takes a list of IPv4 addresses, or special value `_server_address` which will be converted to the address used by the DHCP server.

If the `EmitDNS=` option is enabled but no servers configured, the servers are automatically propagated from an "uplink" interface that has appropriate servers set. The "uplink" interface is determined by the default route of the system with the highest priority. Note that this information is acquired at the time the lease is handed out, and does not take uplink interfaces into account that acquire DNS server information at a later point. If no suitable uplink interface is found the DNS server data from `/etc/resolv.conf` is used. Also, note that the leases are not refreshed if the uplink network configuration changes. To ensure clients regularly acquire the most current uplink DNS server information, it is thus advisable to shorten the DHCP lease time via `MaxLeaseTimeSec=` described above.

This setting can be specified multiple times. If an empty string is specified, then all DNS servers specified earlier are cleared.

Added in version 226.

## `EmitNTP=`, `NTP=`, `EmitSIP=`, `SIP=`, `EmitPOP3=`, `POP3=`, `EmitSMTP=`, `SMTP=`, `EmitLPR=`, `LPR=`

Similar to the `EmitDNS=` and `DNS=` settings described above, these settings configure whether and what server information for the indicate protocol shall be emitted as part of the DHCP lease. The same syntax, propagation semantics and defaults apply as for `EmitDNS=` and `DNS=`.

Added in version 226.

## `EmitRouter=`, `Router=`

The `EmitRouter=` setting takes a boolean value, and configures whether the DHCP lease should contain the router option. The `Router=` setting takes an IPv4 address, and configures the router address to be emitted. When the `Router=` setting is not specified, then the server address will be used for the router option. When the `EmitRouter=` setting is disabled, the `Router=` setting will be ignored. The `EmitRouter=` setting defaults to true, and the `Router=` setting defaults to unset.

Added in version 230.

## `EmitTimezone=`, `Timezone=`

Takes a boolean. Configures whether the DHCP leases handed out to clients shall contain timezone information. Defaults to `yes`. The `Timezone=` setting takes a timezone string (such as `Europe/Berlin` or `UTC`) to pass to clients. If no explicit timezone is set, the system timezone of the local host is propagated, as determined by the `/etc/localtime` symlink.

Added in version 226.

## `EmitDomain=`

Takes a boolean. Configures whether the DHCP leases handed out to clients shall contain domain name information (DHCP option 15). Defaults to `no`.

Added in version 259.

## `Domain=`

Takes a domain name (such as `example.com`) to pass to DHCP clients. This configures the DNS default domain for DHCP clients. When set, DHCP clients will use this as their DNS search domain.

When `EmitDomain=yes` is set but `Domain=` is not configured, the domain name will be automatically derived from the system's fully qualified hostname. For example, if the system's hostname is `host.example.com`, the domain `example.com` will be sent to clients. If the system's hostname does not contain a domain part (e.g., hostname is just `host`), no domain name will be sent to DHCP clients. When empty or unset, defaults to no domain name.

Added in version 259.

## `BootServerAddress=`

Takes an IPv4 address of the boot server used by e.g. PXE boot systems. When specified, this address is sent in the `siaddr` field of the DHCP message header. See [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) for more details. Defaults to unset.

Added in version 251.

## `BootServerName=`

Takes a name of the boot server used by e.g. PXE boot systems. When specified, this name is sent in the DHCP option 66 ("TFTP server name"). See [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html) for more details. Defaults to unset.

Note that typically setting one of `BootServerName=` or `BootServerAddress=` is sufficient, but both can be set too, if desired.

Added in version 251.

## `BootFilename=`

Takes a path or URL to a file loaded by e.g. a PXE boot loader. When specified, this path is sent in the DHCP option 67 ("Bootfile name"). See [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html) for more details. Defaults to unset.

Added in version 251.

## `IPv6OnlyPreferredSec=`

Takes a timespan. Controls the [RFC 8925](https://tools.ietf.org/html/rfc8925) IPv6-Only Preferred option. Specifies the DHCPv4 option to indicate that a host supports an IPv6-only mode and is willing to forgo obtaining an IPv4 address if the network provides IPv6 connectivity. Defaults to unset, and not send the option. The minimum allowed value is 300 seconds.

Added in version 255.

## `SendOption=`

Send a raw option with value via DHCPv4 server. Takes a DHCP option number, data type and data (`option:type:value`). The option number is an integer in the range 1…254. The type takes one of `uint8`, `uint16`, `uint32`, `ipv4address`, `ipv6address`, or `string`. Special characters in the data string may be escaped using [C-style escapes](https://en.wikipedia.org/wiki/Escape_sequences_in_C#Table_of_escape_sequences). This setting can be specified multiple times. If an empty string is specified, then all options specified earlier are cleared. Defaults to unset.

Added in version 244.

## `SendVendorOption=`

Send a vendor option with value via DHCPv4 server. Takes a DHCP option number, data type and data (`option:type:value`). The option number is an integer in the range 1…254. The type takes one of `uint8`, `uint16`, `uint32`, `ipv4address`, or `string`. Special characters in the data string may be escaped using [C-style escapes](https://en.wikipedia.org/wiki/Escape_sequences_in_C#Table_of_escape_sequences). This setting can be specified multiple times. If an empty string is specified, then all options specified earlier are cleared. Defaults to unset.

Added in version 246.

## `RapidCommit=`

Takes a boolean. When true, the server supports [RFC 4039](https://datatracker.ietf.org/doc/html/rfc4039). When a client sends a DHCPDISCOVER message with the Rapid Commit option to the server, then the server will reply with a DHCPACK message to the client, instead of DHCPOFFER. Defaults to true.

Added in version 255.

## `PersistLeases=`

Takes a boolean or special value `runtime`. When `yes`, the DHCP server will load and save leases in the persistent storage. When `runtime`, the DHCP server will load and save leases in the runtime storage, hence bound leases will be lost when the runtime storage is cleared by e.g. by calling `systemctl clean systemd-networkd.service` or the system is rebooted. When `no`, the DHCP server will neither load nor save leases in the persistent storage, hence bound leases will be lost when the interface is reconfigured e.g. by `networkctl reconfigure`, or [systemd-networkd.service(8)](../systemd-networkd.service.8.md) is restarted. Using `runtime` and `no` may cause address conflict on the network after the leases are lost. So, please take an extra care when disable this setting. When unspecified, the value specified in the same setting in [networkd.conf(5)](../networkd.conf.5.md), which defaults to `yes`, will be used.

Added in version 256.

## `LocalLeaseDomain=`

Takes a DNS domain name as argument. If specified, [systemd-networkd.service(8)](../systemd-networkd.service.8.md) will integrate with [systemd-resolved.service(8)](../systemd-resolved.service.8.md) and ensure that the hostnames associated with each handed out DHCP lease may be resolved to the IP addresses of the lease. The hostnames are suffixed with the specified domain name.

Note that this purely about hostname resolution on the local system, i.e. from programs with access to the same `systemd-resolved` instances via D-Bus IPC, Varlink IPC, or the local DNS stub.

Added in version 259.
