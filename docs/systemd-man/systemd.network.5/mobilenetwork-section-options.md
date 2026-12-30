---
title: "systemd.network(5): [MobileNetwork] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BMobileNetwork%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [MobileNetwork] Section Options

This section configures the default setting of the ModemManager integration. See <https://modemmanager.org/docs/modemmanager/> for more information about ModemManager.

Regardless of the [MobileNetwork] section settings consider using the following for LTE modems (take into account that LTE modems do not typically support LLDP because LLDP is a Layer 2 protocol for Ethernet networks and an LTE modem connects to a cellular network, not a local Ethernet LAN):

```
[Network]
LLDP=no
LinkLocalAddressing=no
IPv6AcceptRA=no
```

The following options are available in the [MobileNetwork] section:

## `APN=`

An Access Point Name (APN) is the name of a gateway between a mobile network (GSM, GPRS, 3G, 4G and 5G) and another computer network. Required in 3GPP. Defaults to unset and no attempt to establish the connection is made.

Added in version 260.

## `AllowedAuthenticationMechanisms=`

Authentication method to use. Specifies the white-space separated list of `none`, `pap`, `chap`, `mschap`, `mschapv2`, or `eap` methods. Optional in 3GPP. Defaults to unset and an automatically picked authentication method will be used.

Added in version 260.

## `User=`

User name (if any) required by the network. Optional in 3GPP. Defaults to unset.

Added in version 260.

## `Password=`

Password (if any) required by the network. Optional in 3GPP. Defaults to unset.

Added in version 260.

## `IPFamily=`

Addressing type. Takes one of `ipv4`, `ipv6`, `both`, or `any`. Optional in 3GPP and CDMA. Defaults to unset and automatically selected.

Added in version 260.

## `AllowRoaming=`

A boolean. When true, connection is allowed during roaming. When false, connection is not allowed during roaming. Optional in 3GPP. Defaults to `yes`.

Added in version 260.

## `PIN=`

SIM-PIN unlock code. Defaults to unset.

Added in version 260.

## `OperatorId=`

ETSI MCC-MNC of a network to force registration. Defaults to unset.

Added in version 260.

## `RouteMetric=`

Set the routing metric for routes specified by the mobile network (including the prefix route added for the specified prefix). Takes an unsigned integer in the range 0…4294967295. When unset or set to 0, the kernel's default value will be used.

Added in version 260.

## `UseGateway=`

When true (the default), the router address will be configured as the default gateway.

Added in version 260.
