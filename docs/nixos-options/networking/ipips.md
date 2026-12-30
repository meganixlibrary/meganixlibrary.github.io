---
title: "networking.ipips"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.ipips"
license: "MIT"
options: 7
---

# networking.ipips

## `networking.ipips`

This option allows you to define interfaces encapsulating IP packets within IP packets; which should be automatically created.

For example, this allows you to create 4in6 (RFC 2473) or IP within IP (RFC 2003) tunnels.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  wan4in6 = {
    remote = "2001:db8::1";
    local = "2001:db8::3";
    dev = "wan6";
    encapsulation.type = "4in6";
    encapsulation.limit = 0;
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.ipips.<name>.dev`

The underlying network device on which the tunnel resides.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"wan6"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.ipips.<name>.encapsulation.limit`

For an IPv6-based tunnel, the maximum number of nested encapsulation to allow. 0 means no nesting, "none" unlimited.

**Type:** `value "none" (singular enum) or (unsigned integer, meaning >=0)`

**Default:**

```nix
4
```

**Example:**

```nix
"none"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.ipips.<name>.encapsulation.type`

Select the encapsulation type:

- `ipip` to create an IPv4 within IPv4 tunnel (RFC 2003).

- `4in6` to create a 4in6 tunnel (RFC 2473);

- `ip6ip6` to create an IPv6 within IPv6 tunnel (RFC 2473);

> **Note:** For encapsulating IPv6 within IPv4 packets, see the ad-hoc [`networking.sits`](sits.md#networkingsits-1) option.

**Type:** `one of "ipip", "4in6", "ip6ip6"`

**Default:**

```nix
"ipip"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.ipips.<name>.local`

The address of the local endpoint which the remote side should send packets to.

**Type:** `string`

**Example:**

```nix
"2001:db8::3"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.ipips.<name>.remote`

The address of the remote endpoint to forward traffic over.

**Type:** `string`

**Example:**

```nix
"2001:db8::1"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.ipips.<name>.ttl`

The time-to-live of the connection to the remote tunnel endpoint.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
255
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
