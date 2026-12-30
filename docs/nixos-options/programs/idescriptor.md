---
title: "programs.idescriptor"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.idescriptor"
license: "MIT"
options: 3
---

# programs.idescriptor

## `programs.idescriptor.enable`

Whether to enable iDescriptor, a cross-platform iDevice management tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/idescriptor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/idescriptor.nix)

## `programs.idescriptor.package`

The idescriptor package to use.

**Type:** `package`

**Default:**

```nix
pkgs.idescriptor
```

**Declared in:** [nixos/modules/programs/idescriptor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/idescriptor.nix)

## `programs.idescriptor.users`

Users to be added to the idevice group.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/idescriptor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/idescriptor.nix)
