---
title: "programs.winbox"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.winbox"
license: "MIT"
options: 3
---

# programs.winbox

## `programs.winbox.enable`

Whether to enable MikroTik Winbox.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/winbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/winbox.nix)

## `programs.winbox.package`

The winbox package to use.

**Type:** `package`

**Default:**

```nix
pkgs.winbox
```

**Declared in:** [nixos/modules/programs/winbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/winbox.nix)

## `programs.winbox.openFirewall`

Whether to open ports for the MikroTik Neighbor Discovery protocol. Required for Winbox neighbor discovery.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/winbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/winbox.nix)
