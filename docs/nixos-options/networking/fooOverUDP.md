---
title: "networking.fooOverUDP"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.fooOverUDP"
license: "MIT"
options: 6
---

# networking.fooOverUDP

## `networking.fooOverUDP`

This option allows you to configure Foo Over UDP and Generic UDP Encapsulation endpoints. See `ip-fou(8)` for details.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  backup = {
    port = 9002;
  };
  primary = {
    local = {
      address = "192.0.2.1";
      dev = "eth0";
    };
    port = 9001;
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.fooOverUDP.<name>.local`

Local address (and optionally device) to bind to using the given port.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  address = "203.0.113.22";
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.fooOverUDP.<name>.local.address`

Local address to bind to. The address must be available when the FOU endpoint is created, using the scripted network setup this can be achieved either by setting `dev` or adding dependency information to `systemd.services.<name>-fou-encap`; it isn't supported when using networkd.

**Type:** `string`

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.fooOverUDP.<name>.local.dev`

Network device to bind to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"eth0"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.fooOverUDP.<name>.port`

Local port of the encapsulation UDP socket.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.fooOverUDP.<name>.protocol`

Protocol number of the encapsulated packets. Specifying `null` (the default) creates a GUE endpoint, specifying a protocol number will create a FOU endpoint.

**Type:** `null or integer between 1 and 255 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
