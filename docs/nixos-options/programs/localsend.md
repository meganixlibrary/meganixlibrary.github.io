---
title: "programs.localsend"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.localsend"
license: "MIT"
options: 3
---

# programs.localsend

## `programs.localsend.enable`

Whether to enable localsend, an open source cross-platform alternative to AirDrop.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/localsend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/localsend.nix)

## `programs.localsend.package`

The localsend package to use.

**Type:** `package`

**Default:**

```nix
pkgs.localsend
```

**Declared in:** [nixos/modules/programs/localsend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/localsend.nix)

## `programs.localsend.openFirewall`

Whether to enable opening the firewall port 53317 for receiving files.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/localsend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/localsend.nix)
