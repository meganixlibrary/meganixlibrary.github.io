---
title: "networking.ucarp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.ucarp"
license: "MIT"
options: 18
---

# networking.ucarp

## `networking.ucarp.enable`

Whether to enable ucarp, userspace implementation of CARP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.package`

The ucarp package to use. Please note that the default package, pkgs.ucarp, has not received any upstream updates for a long time and can be considered as unmaintained.

**Type:** `package`

**Default:**

```nix
pkgs.ucarp
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.addr`

Virtual shared IP address.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.advBase`

Advertisement frequency in seconds.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.advSkew`

Advertisement skew in seconds.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.deadratio`

Ratio to consider a host as dead.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.downscript`

Command to run after become backup, the interface name, virtual address and optional extra parameters are passed as arguments.

**Type:** `absolute path`

**Example:**

```nix
pkgs.writeScript "downscript" ''
  #!/bin/sh
  ${pkgs.iproute2}/bin/ip addr del "$2"/24 dev "$1"
'';
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.extraParam`

Extra parameter to pass to the up/down scripts.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.ignoreIfState`

Ignore interface state, e.g., down or no carrier.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.interface`

Network interface to bind to.

**Type:** `string`

**Example:**

```nix
"eth0"
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.neutral`

Do not run downscript at start if the host is the backup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.noMcast`

Use broadcast instead of multicast advertisements.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.passwordFile`

File containing shared password between CARP hosts.

**Type:** `string`

**Example:**

```nix
"/run/keys/ucarp-password"
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.preempt`

Enable preemptive failover. Thus, this host becomes the CARP master as soon as possible.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.shutdown`

Call downscript at exit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.srcIp`

Source (real) IP address of this host.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.upscript`

Command to run after become master, the interface name, virtual address and optional extra parameters are passed as arguments.

**Type:** `absolute path`

**Example:**

```nix
pkgs.writeScript "upscript" ''
  #!/bin/sh
  ${pkgs.iproute2}/bin/ip addr add "$2"/24 dev "$1"
'';
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)

## `networking.ucarp.vhId`

Virtual IP identifier shared between CARP hosts.

**Type:** `integer between 1 and 255 (both inclusive)`

**Example:**

```nix
1
```

**Declared in:** [nixos/modules/services/networking/ucarp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ucarp.nix)
