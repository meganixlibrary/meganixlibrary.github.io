---
title: "services.pppd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pppd"
license: "MIT"
options: 7
---

# services.pppd

## `services.pppd.enable`

Whether to enable pppd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pppd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pppd.nix)

## `services.pppd.package`

The ppp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ppp
```

**Declared in:** [nixos/modules/services/networking/pppd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pppd.nix)

## `services.pppd.peers`

pppd peers.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/pppd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pppd.nix)

## `services.pppd.peers.<name>.enable`

Whether to enable this PPP peer.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/pppd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pppd.nix)

## `services.pppd.peers.<name>.autostart`

Whether the PPP session is automatically started at boot time.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/pppd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pppd.nix)

## `services.pppd.peers.<name>.config`

pppd configuration for this peer, see the `pppd(8)` man page.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/pppd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pppd.nix)

## `services.pppd.peers.<name>.name`

Name of the PPP peer.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"dialup"
```

**Declared in:** [nixos/modules/services/networking/pppd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pppd.nix)
