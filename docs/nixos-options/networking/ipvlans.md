---
title: "networking.ipvlans"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.ipvlans"
license: "MIT"
options: 4
---

# networking.ipvlans

## `networking.ipvlans`

This option allows you to define ipvlan interfaces which should be automatically created.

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
    mode = "l2";
    flags = "vepa";
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.ipvlans.<name>.flags`

The flags of the ipvlan device.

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

## `networking.ipvlans.<name>.interface`

The interface the ipvlan will transmit packets through.

**Type:** `string`

**Example:**

```nix
"enp4s0"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.ipvlans.<name>.mode`

The mode of the interface.

**Type:** `one of "l2", "l3", "l3s"`

**Default:**

```nix
"l2"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
