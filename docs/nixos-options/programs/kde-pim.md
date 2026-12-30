---
title: "programs.kde-pim"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.kde-pim"
license: "MIT"
options: 4
---

# programs.kde-pim

## `programs.kde-pim.enable`

Whether to enable KDE PIM base packages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/kde-pim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kde-pim.nix)

## `programs.kde-pim.kmail`

Whether to enable KMail.

**Type:** `boolean`

**Default:**

```nix
"config.programs.kde-pim.enable"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/kde-pim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kde-pim.nix)

## `programs.kde-pim.kontact`

Whether to enable Kontact.

**Type:** `boolean`

**Default:**

```nix
"config.programs.kde-pim.enable"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/kde-pim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kde-pim.nix)

## `programs.kde-pim.merkuro`

Whether to enable Merkuro.

**Type:** `boolean`

**Default:**

```nix
"config.programs.kde-pim.enable"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/kde-pim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/kde-pim.nix)
