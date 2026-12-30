---
title: "networking"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking"
license: "MIT"
options: 21
---

# networking

More options under `networking` are on their own pages: see [the list](index/_module-security.md#options-under-networking).

## `networking.enableB43Firmware`

Turn on this option if you want firmware for the NICs supported by the b43 module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/network/b43.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/network/b43.nix)

## `networking.enableIPv6`

Whether to enable support for IPv6.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.enableIntel2200BGFirmware`

Turn on this option if you want firmware for the Intel PRO/Wireless 2200BG to be loaded automatically. This is required if you want to use this device.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/network/intel-2200bg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/network/intel-2200bg.nix)

## `networking.defaultGatewayWindowSize`

The window size of the default gateway. It limits maximal data bursts that TCP peers are allowed to send to us.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
524288
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.domain`

The system domain name. Used to populate the `fqdn` value.

> **Warning:** The domain name is not configured for DNS resolution purposes, see `search` instead.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"home.arpa"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.extraHosts`

Additional verbatim entries to be appended to `/etc/hosts`. For adding hosts from derivation results, use [`networking.hostFiles`](#networkinghostfiles) instead.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"192.168.0.1 lanlocalhost"
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.fqdn`

The fully qualified domain name (FQDN) of this host. By default, it is the result of combining `networking.hostName` and `networking.domain.`

Using this option will result in an evaluation error if the hostname is empty or no domain is specified.

Modules that accept a mere `networking.hostName` but prefer a fully qualified domain name may use `networking.fqdnOrHostName` instead.

**Type:** `string`

**Default:**

```nix
"${networking.hostName}.${networking.domain}"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.fqdnOrHostName`

Either the fully qualified domain name (FQDN), or just the host name if it does not exist.

This is a convenience option for modules to read instead of `fqdn` when a mere `hostName` is also an acceptable value; this option does not throw an error when `domain` or `fqdn` is unset.

**Type:** `string` (read only)

**Default:**

```nix
if config.networking.domain != null || config.networking.fqdn is set then config.networking.fqdn else config.networking.hostName
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.hostFiles`

Files that should be concatenated together to form `/etc/hosts`.

**Type:** `list of absolute path`

**Default:**

Hosts from [`networking.hosts`](#networkinghosts) and [`networking.extraHosts`](#networkingextrahosts)

**Example:**

```nix
[ "${pkgs.my-blocklist-package}/share/my-blocklist/hosts" ]
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.hostId`

The 32-bit host ID of the machine, formatted as 8 hexadecimal characters.

You should try to make this ID unique among your machines. You can generate a random 32-bit ID using the following commands:

`head -c 8 /etc/machine-id`

(this derives it from the machine-id that systemd generates) or

`head -c4 /dev/urandom | od -A none -t x4`

The primary use case is to ensure when using ZFS that a pool isn't imported accidentally on a wrong machine.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"4e98920d"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.hostName`

The name of the machine. Leave it empty if you want to obtain it from a DHCP server (if using DHCP). The hostname must be a valid DNS label (see RFC 1035 section 2.3.1: "Preferred name syntax", RFC 1123 section 2.1: "Host Names and Numbers") and as such must not contain the domain part. This means that the hostname must start with a letter or digit, end with a letter or digit, and have as interior characters only letters, digits, and hyphen. The maximum length is 63 characters. Additionally it is recommended to only use lower-case characters. If (e.g. for legacy reasons) a FQDN is required as the Linux kernel network node hostname (uname --nodename) the option boot.kernel.sysctl."kernel.hostname" can be used as a workaround (but the 64 character limit still applies).

WARNING: Do not use underscores (\_) or you may run into unexpected issues.

**Type:** `string matching the pattern ^$|^[[:alnum:]]([[:alnum:]_-]{0,61}[[:alnum:]])?$`

**Default:**

```nix
config.system.nixos.distroId
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.hosts`

Locally defined maps of hostnames to IP addresses.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "127.0.0.1" = [ "foo.bar.baz" ];
  "192.168.0.2" = [ "fileserver.local" "nameserver.local" ];
};
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.localCommands`

Shell commands to be executed after all the network interfaces have been created, but not necessarily fully configured.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"text=anything; echo You can put $text here."
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.nameservers`

The list of nameservers. It can be left empty if it is auto-detected through DHCP.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "130.161.158.4"
  "130.161.33.17"
]
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.search`

The list of domain search paths that are considered for resolving hostnames with fewer dots than configured in the `ndots` option, which defaults to 1 if unset.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "example.com"
  "home.arpa"
]
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.tempAddresses`

Whether to enable IPv6 Privacy Extensions for interfaces not configured explicitly in [`networking.interfaces.<name>.tempAddress`](networking/interfaces.md#networkinginterfacesnametempaddress).

This sets the ipv6.conf.\*.use_tempaddr sysctl for all interfaces. Possible values are:

- `"default"` to generate IPv6 temporary addresses and use these as source addresses in routing;
- `"disabled"` to completely disable IPv6 temporary addresses;
- `"enabled"` to generate IPv6 temporary addresses but still use EUI-64 addresses as source addresses;

**Type:** `one of "default", "disabled", "enabled"`

**Default:**

```nix
if ${config.networking.enableIPv6} then "default" else "disabled"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.timeServers`

The set of NTP servers from which to synchronise.

**Type:** `list of string`

**Default:**

```nix
[
  "0.nixos.pool.ntp.org"
  "1.nixos.pool.ntp.org"
  "2.nixos.pool.ntp.org"
  "3.nixos.pool.ntp.org"
]
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.useDHCP`

Whether to use DHCP to obtain an IP address and other configuration for all network interfaces that do not have any manually configured IPv4 addresses.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.useHostResolvConf`

In containers, whether to use the `resolv.conf` supplied by the host.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.useNetworkd`

Whether we should use networkd as the network configuration backend or the legacy script based system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.usePredictableInterfaceNames`

Whether to assign [predictable names to network interfaces](https://www.freedesktop.org/wiki/Software/systemd/PredictableNetworkInterfaceNames/). If enabled, interfaces are assigned names that contain topology information (e.g. `wlp3s0`) and thus should be stable across reboots. If disabled, names depend on the order in which interfaces are discovered by the kernel, which may change randomly across reboots; for instance, you may find `eth0` and `eth1` flipping unpredictably.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)
