---
title: "networking.greTunnels"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.greTunnels"
license: "MIT"
options: 6
---

# networking.greTunnels

## `networking.greTunnels`

This option allows you to define Generic Routing Encapsulation (GRE) tunnels.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  greBridge = {
    remote = "10.0.0.1";
    local = "10.0.0.22";
    dev = "enp4s0f0";
    type = "tap";
    ttl = 255;
  };
  gre6Tunnel = {
    remote = "fd7a:5634::1";
    local = "fd7a:5634::2";
    dev = "enp4s0f0";
    type = "tun6";
    ttl = 255;
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.greTunnels.<name>.dev`

The underlying network device on which the tunnel resides.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"enp4s0f0"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.greTunnels.<name>.local`

The address of the local endpoint which the remote side should send packets to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"10.0.0.22"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.greTunnels.<name>.remote`

The address of the remote endpoint to forward traffic over.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"10.0.0.1"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.greTunnels.<name>.ttl`

The time-to-live/hoplimit of the connection to the remote tunnel endpoint.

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

## `networking.greTunnels.<name>.type`

Whether the tunnel routes layer 2 (tap) or layer 3 (tun) traffic.

**Type:** `one of "tun", "tap", "tun6", "tap6"`

**Default:**

```nix
"tap"
```

**Example:**

```nix
"tap"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
