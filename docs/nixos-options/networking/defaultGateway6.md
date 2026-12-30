---
title: "networking.defaultGateway6"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.defaultGateway6"
license: "MIT"
options: 5
---

# networking.defaultGateway6

## `networking.defaultGateway6`

The default ipv6 gateway. It can be left empty if it is auto-detected through DHCP. It can be specified as a string or an option set along with a network interface.

**Type:** `null or ((submodule) or string convertible to it)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  address = "2001:4d0:1e04:895::1";
  interface = "enp3s0";
  source = "2001:4d0:1e04:895::2";
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.defaultGateway6.address`

The default gateway address.

**Type:** `string`

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.defaultGateway6.interface`

The default gateway interface.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"enp0s3"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.defaultGateway6.metric`

The default gateway metric/preference.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
42
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.defaultGateway6.source`

The default source address.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
