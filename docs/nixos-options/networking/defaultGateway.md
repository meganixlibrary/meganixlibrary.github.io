---
title: "networking.defaultGateway"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.defaultGateway"
license: "MIT"
options: 5
---

# networking.defaultGateway

## `networking.defaultGateway`

The default gateway. It can be left empty if it is auto-detected through DHCP. It can be specified as a string or an option set along with a network interface.

**Type:** `null or ((submodule) or string convertible to it)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  address = "131.211.84.1";
  interface = "enp3s0";
  source = "131.211.84.2";
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.defaultGateway.address`

The default gateway address.

**Type:** `string`

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.defaultGateway.interface`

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

## `networking.defaultGateway.metric`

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

## `networking.defaultGateway.source`

The default source address.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
