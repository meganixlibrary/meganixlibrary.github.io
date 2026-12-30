---
title: "services.openarena"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openarena"
license: "MIT"
options: 4
---

# services.openarena

## `services.openarena.enable`

Whether to enable OpenArena game server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/openarena.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/openarena.nix)

## `services.openarena.package`

The openarena package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openarena
```

**Declared in:** [nixos/modules/services/games/openarena.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/openarena.nix)

## `services.openarena.extraFlags`

Extra flags to pass to `oa_ded`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "+set dedicated 2"
  "+set sv_hostname 'My NixOS OpenArena Server'"
  "+map oa_dm1"
]
```

**Declared in:** [nixos/modules/services/games/openarena.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/openarena.nix)

## `services.openarena.openPorts`

Whether to open firewall ports for OpenArena

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/openarena.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/openarena.nix)
