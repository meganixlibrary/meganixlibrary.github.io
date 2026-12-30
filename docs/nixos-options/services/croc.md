---
title: "services.croc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.croc"
license: "MIT"
options: 5
---

# services.croc

## `services.croc.enable`

Whether to enable croc relay.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/croc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/croc.nix)

## `services.croc.debug`

Whether to enable debug logs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/croc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/croc.nix)

## `services.croc.openFirewall`

Whether to enable opening of the peer port(s) in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/croc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/croc.nix)

## `services.croc.pass`

Password or passwordfile for the relay.

**Type:** `absolute path or string`

**Default:**

```nix
"pass123"
```

**Declared in:** [nixos/modules/services/networking/croc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/croc.nix)

## `services.croc.ports`

Ports of the relay.

**Type:** `list of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
[
  9009
  9010
  9011
  9012
  9013
]
```

**Declared in:** [nixos/modules/services/networking/croc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/croc.nix)
