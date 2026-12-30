---
title: "networking.sits"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.sits"
license: "MIT"
options: 9
---

# networking.sits

## `networking.sits`

This option allows you to define interfaces encapsulating IPv6 packets within IPv4 packets; which should be automatically created.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  hurricane = {
    remote = "10.0.0.1";
    local = "10.0.0.22";
    ttl = 255;
  };
  msipv6 = {
    remote = "192.168.0.1";
    dev = "enp3s0";
    ttl = 127;
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.sits.<name>.dev`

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

## `networking.sits.<name>.encapsulation`

Configures the type of encapsulation.

**Type:** `null or (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  port = 9001;
  type = "fou";
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.sits.<name>.encapsulation.port`

Destination port when using UDP encapsulation.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
9001
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.sits.<name>.encapsulation.sourcePort`

Source port when using UDP encapsulation. Will be chosen automatically by the kernel if unset.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
9002
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.sits.<name>.encapsulation.type`

Select the encapsulation type:

- `6in4`: the IPv6 packets are encapsulated using the 6in4 protocol (formerly known as SIT, RFC 4213);

- `gue`: the IPv6 packets are encapsulated in UDP packets using the Generic UDP Encapsulation (GUE) scheme;

- `foo`: the IPv6 packets are encapsulated in UDP packets using the Foo over UDP (FOU) scheme.

**Type:** `one of "6in4", "fou", "gue"`

**Default:**

```nix
"6in4"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.sits.<name>.local`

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

## `networking.sits.<name>.remote`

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

## `networking.sits.<name>.ttl`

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
