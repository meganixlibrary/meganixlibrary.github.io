---
title: "networking.macvlans"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.macvlans"
license: "MIT"
options: 3
---

# networking.macvlans

## `networking.macvlans`

This option allows you to define macvlan interfaces which should be automatically created.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  wan = {
    interface = "enp2s0";
    mode = "vepa";
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.macvlans.<name>.interface`

The interface the macvlan will transmit packets through.

**Type:** `string`

**Example:**

```nix
"enp4s0"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.macvlans.<name>.mode`

The mode of the macvlan device.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"vepa"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
