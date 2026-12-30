---
title: "networking.vlans"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.vlans"
license: "MIT"
options: 3
---

# networking.vlans

## `networking.vlans`

This option allows you to define vlan devices that tag packets on top of a physical interface. The value of this option is an attribute set. Each attribute specifies a vlan, with the name specifying the name of the vlan interface.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  vlan0 = {
    id = 3;
    interface = "enp3s0";
  };
  vlan1 = {
    id = 1;
    interface = "wlan0";
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vlans.<name>.id`

The vlan identifier

**Type:** `signed integer`

**Example:**

```nix
1
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vlans.<name>.interface`

The interface the vlan will transmit packets through.

**Type:** `string`

**Example:**

```nix
"enp4s0"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
