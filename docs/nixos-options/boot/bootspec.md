---
title: "boot.bootspec"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.bootspec"
license: "MIT"
options: 3
---

# boot.bootspec

## `boot.bootspec.enableValidation`

Whether to enable the validation of bootspec documents for each build. This will introduce Go in the build-time closure as we are relying on [Cuelang](https://cuelang.org/) for schema validation. Enable this option if you want to ascertain that your documents are correct .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/activation/bootspec.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/activation/bootspec.nix)

## `boot.bootspec.package`

The bootspec package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bootspec
```

**Declared in:** [nixos/modules/system/activation/bootspec.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/activation/bootspec.nix)

## `boot.bootspec.extensions`

User-defined data that extends the bootspec document.

To reduce incompatibility and prevent names from clashing between applications, it is **highly recommended** to use a unique namespace for your extensions.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/activation/bootspec.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/activation/bootspec.nix)
