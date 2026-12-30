---
title: "systemd.network(5): [DHCPServerStaticLease] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BDHCPServerStaticLease%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [DHCPServerStaticLease] Section Options

The `[DHCPServerStaticLease]` section configures a static DHCP lease to assign a fixed IPv4 address to a specific device based on its MAC address. This section can be specified multiple times.

## `MACAddress=`

The hardware address of a device to match. This key is mandatory.

Added in version 249.

## `Address=`

The IPv4 address that should be assigned to the device that was matched with `MACAddress=`. This key is mandatory.

Added in version 249.

## `Hostname=`

The hostname to send to the client in DHCP replies. This can be either a simple hostname (e.g., `mydevice`) or a fully qualified domain name (e.g., `mydevice.example.com`), following RFC 1123 naming conventions. Each label can be up to 63 characters, with a total maximum length of 253 characters for FQDNs. When this option is set, the DHCP server will include the hostname in DHCP replies (both OFFER and ACK) to the client with the matched MAC address.

The server automatically selects the appropriate DHCP option based on the hostname format: simple hostnames (single DNS label) are sent via option 12 (Host Name) per RFC 2132, while FQDNs with multiple labels are sent via option 81 (Client FQDN) per RFC 4702 using DNS wire format encoding. The configured hostname is sent unconditionally, any hostname requested by the client in its DHCP message is ignored.

Added in version 259.
