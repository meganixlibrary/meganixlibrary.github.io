---
title: "services.tayga"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tayga"
license: "MIT"
options: 19
---

# services.tayga

## `services.tayga.enable`

Whether to enable Tayga.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.package`

The tayga package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tayga
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.dataDir`

Directory for persistent data.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/tayga"
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv4`

IPv4-specific configuration.

**Type:** `submodule`

**Example:**

```nix
{
  address = "192.0.2.0";
  router = {
    address = "192.0.2.1";
  };
  pool = {
    address = "192.0.2.1";
    prefixLength = 24;
  };
}
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv4.address`

The source IPv4 address of the TAYGA server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv4.pool`

The pool of IPv4 addresses which are used for translation.

**Type:** `null or (submodule)`

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv4.pool.address`

IPv4 address.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv4.pool.prefixLength`

Subnet mask of the interface, specified as the number of bits in the prefix ("24").

**Type:** `integer between 0 and 32 (both inclusive)`

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv4.router.address`

The IPv4 address of the router.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv6`

IPv6-specific configuration.

**Type:** `submodule`

**Example:**

```nix
{
  address = "2001:db8::1";
  router = {
    address = "64:ff9b::1";
  };
  pool = {
    address = "64:ff9b::";
    prefixLength = 96;
  };
}
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv6.address`

The source IPv6 address of the TAYGA server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv6.pool`

The pool of IPv6 addresses which are used for translation.

**Type:** `null or (submodule)`

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv6.pool.address`

IPv6 address.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv6.pool.prefixLength`

Subnet mask of the interface, specified as the number of bits in the prefix ("64").

**Type:** `integer between 0 and 128 (both inclusive)`

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.ipv6.router.address`

The IPv6 address of the router.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.log`

Packet errors to log (drop, reject, icmp, self)

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "drop" "reject" "icmp" "self" ]
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.mappings`

Static IPv4 -> IPv6 host mappings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "192.168.5.42" = "2001:db8:1:4444::1";
  "192.168.5.43" = "2001:db8:1:4444::2";
  "192.168.255.2" = "2001:db8:1:569::143";
}
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.tunDevice`

Name of the nat64 tun device.

**Type:** `string`

**Default:**

```nix
"nat64"
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)

## `services.tayga.wkpfStrict`

Enable restrictions on the use of the well-known prefix (64:ff9b::/96) - prevents translation of non-global IPv4 ranges when using the well-known prefix. Must be enabled for RFC 6052 compatibility.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tayga.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tayga.nix)
