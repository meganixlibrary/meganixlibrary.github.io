---
title: "programs.weylus"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.weylus"
license: "MIT"
options: 4
---

# programs.weylus

## `programs.weylus.enable`

Whether to enable weylus, which turns your smart phone into a graphic tablet/touch screen for your computer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/weylus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/weylus.nix)

## `programs.weylus.package`

The weylus package to use.

**Type:** `package`

**Default:**

```nix
pkgs.weylus
```

**Declared in:** [nixos/modules/programs/weylus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/weylus.nix)

## `programs.weylus.openFirewall`

Open ports needed for the functionality of the program.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/weylus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/weylus.nix)

## `programs.weylus.users`

To enable stylus and multi-touch support, the user you're going to use must be added to this list. These users can synthesize input events system-wide, even when another user is logged in - untrusted users should not be added.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/weylus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/weylus.nix)
