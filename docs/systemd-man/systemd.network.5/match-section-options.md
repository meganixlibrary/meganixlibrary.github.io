---
title: "systemd.network(5): [Match] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BMatch%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [Match] Section Options

The network file contains a [Match] section, which determines if a given network file may be applied to a given interface; and a [Network] section specifying how the interface should be configured. The first (in alphanumeric order) of the network files that matches a given interface is applied, all later files are ignored, even if they match as well.

Note that any network interfaces that have the `ID_NET_MANAGED_BY=` udev property set will never be matched by any .network files – unless the property's value is the string `io.systemd.Network` – even if the [Match] section would otherwise match. This may be used to exclude specific network interfaces from [systemd-networkd(8)](../systemd-networkd.service.8.md)'s management, while keeping the [Match] section generic. The `ID_NET_MANAGED_BY=` property thus declares intended *ownership* of the device, and permits ensuring that concurrent network management implementations do not compete for management of specific devices.

A network file is said to match a network interface if all matches specified by the [Match] section are satisfied. When a network file does not contain valid settings in [Match] section, then the file will match all interfaces and `systemd-networkd` warns about that. Hint: to avoid the warning and to make it clear that all interfaces shall be matched, add the following:

```
Name=*
```

The following keys are accepted:

## `MACAddress=`

A whitespace-separated list of hardware addresses. The acceptable formats are:

- `colon-delimited hexadecimal`

  Each field must be one byte. E.g. `12:34:56:78:90:ab` or `AA:BB:CC:DD:EE:FF`.

  Added in version 250.

- `hyphen-delimited hexadecimal`

  Each field must be one byte. E.g. `12-34-56-78-90-ab` or `AA-BB-CC-DD-EE-FF`.

  Added in version 250.

- `dot-delimited hexadecimal`

  Each field must be two bytes. E.g. `1234.5678.90ab` or `AABB.CCDD.EEFF`.

  Added in version 250.

- `IPv4 address format`

  E.g. `127.0.0.1` or `192.168.0.1`.

  Added in version 250.

- `IPv6 address format`

  E.g. `2001:0db8:85a3::8a2e:0370:7334` or `::1`.

  Added in version 250.

The total length of each MAC address must be 4 (for IPv4 tunnel), 6 (for Ethernet), 16 (for IPv6 tunnel), or 20 (for InfiniBand). This option may appear more than once, in which case the lists are merged. If the empty string is assigned to this option, the list of hardware addresses defined prior to this is reset. Defaults to unset.

Added in version 211.

## `PermanentMACAddress=`

A whitespace-separated list of hardware's permanent addresses. While `MACAddress=` matches the device's current MAC address, this matches the device's permanent MAC address, which may be different from the current one. Use full colon-, hyphen- or dot-delimited hexadecimal, or IPv4 or IPv6 address format. This option may appear more than once, in which case the lists are merged. If the empty string is assigned to this option, the list of hardware addresses defined prior to this is reset. Defaults to unset.

Added in version 245.

## `Path=`

A whitespace-separated list of shell-style globs matching the persistent path, as exposed by the udev property `ID_PATH`.

Added in version 211.

## `Driver=`

A whitespace-separated list of shell-style globs matching the driver currently bound to the device, as exposed by the udev property `ID_NET_DRIVER` of its parent device, or if that is not set, the driver as exposed by `ethtool -i` of the device itself. If the list is prefixed with a "!", the test is inverted.

Added in version 211.

## `Type=`

A whitespace-separated list of shell-style globs matching the device type, as exposed by `networkctl list`. If the list is prefixed with a "!", the test is inverted. Some valid values are `ether`, `loopback`, `wlan`, `wwan`. Valid types are named either from the udev `DEVTYPE` attribute, or `ARPHRD_` macros in `linux/if_arp.h`, so this is not comprehensive.

Added in version 211.

## `Kind=`

A whitespace-separated list of shell-style globs matching the device kind, as exposed by `networkctl status INTERFACE` or `ip -d link show INTERFACE`. If the list is prefixed with a "!", the test is inverted. Some valid values are `bond`, `bridge`, `gre`, `tun`, `veth`. Valid kinds are given by netlink's `IFLA_INFO_KIND` attribute, so this is not comprehensive.

Added in version 251.

## `Property=`

A whitespace-separated list of udev property names with their values after equals sign (`=`). If multiple properties are specified, the test results are ANDed. If the list is prefixed with a "!", the test is inverted. If a value contains white spaces, then please quote whole key and value pair. If a value contains quotation, then please escape the quotation with `\`.

Example: if a .link file has the following:

```
Property=ID_MODEL_ID=9999 "ID_VENDOR_FROM_DATABASE=vendor name" "KEY=with \"quotation\""
```

then, the .link file matches only when an interface has all the above three properties.

Added in version 243.

## `Name=`

A whitespace-separated list of shell-style globs matching the device name, as exposed by the udev property `INTERFACE`, or device's alternative names. If the list is prefixed with a "!", the test is inverted.

Added in version 211.

## `WLANInterfaceType=`

A whitespace-separated list of wireless network type. Supported values are `ad-hoc`, `station`, `ap`, `ap-vlan`, `wds`, `monitor`, `mesh-point`, `p2p-client`, `p2p-go`, `p2p-device`, `ocb`, and `nan`. If the list is prefixed with a "!", the test is inverted.

Added in version 244.

## `SSID=`

A whitespace-separated list of shell-style globs matching the SSID of the currently connected wireless LAN. If the list is prefixed with a "!", the test is inverted.

Added in version 244.

## `BSSID=`

A whitespace-separated list of hardware address of the currently connected wireless LAN. Use full colon-, hyphen- or dot-delimited hexadecimal. See the example in `MACAddress=`. This option may appear more than once, in which case the lists are merged. If the empty string is assigned to this option, the list is reset.

Added in version 244.

## `Host=`

Matches against the hostname or machine ID of the host. See `ConditionHost=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 211.

## `Virtualization=`

Checks whether the system is executed in a virtualized environment and optionally test whether it is a specific implementation. See `ConditionVirtualization=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 211.

## `KernelCommandLine=`

Checks whether a specific kernel command line option is set. See `ConditionKernelCommandLine=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 211.

## `KernelVersion=`

Checks whether the kernel version (as reported by `uname -r`) matches a certain expression. See `ConditionKernelVersion=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 237.

## `Version=`

Checks whether a software version matches a certain expression. See `ConditionVersion=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 258.

## `Credential=`

Checks whether the specified credential was passed to the `systemd-udevd.service` service. See [System and Service Credentials](https://systemd.io/CREDENTIALS) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 252.

## `Architecture=`

Checks whether the system is running on a specific architecture. See `ConditionArchitecture=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 211.

## `Firmware=`

Checks whether the system is running on a machine with the specified firmware. See `ConditionFirmware=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 249.

## `MachineTag=`

Matches against the tags assigned to the local machine. See `ConditionMachineTag=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 262.
