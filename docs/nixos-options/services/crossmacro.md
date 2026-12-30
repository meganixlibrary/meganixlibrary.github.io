---
title: "services.crossmacro"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.crossmacro"
license: "MIT"
options: 4
---

# services.crossmacro

## `services.crossmacro.enable`

Whether to enable CrossMacro, a cross-platform mouse and keyboard macro application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/crossmacro.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/crossmacro.nix)

## `services.crossmacro.package`

The crossmacro package to use.

**Type:** `package`

**Default:**

```nix
pkgs.crossmacro
```

**Declared in:** [nixos/modules/services/desktops/crossmacro.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/crossmacro.nix)

## `services.crossmacro.daemonPackage`

The crossmacro-daemon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.crossmacro-daemon
```

**Declared in:** [nixos/modules/services/desktops/crossmacro.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/crossmacro.nix)

## `services.crossmacro.users`

Local or directory-service identities granted access to CrossMacro.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "alice"
  "bob"
]
```

**Declared in:** [nixos/modules/services/desktops/crossmacro.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/crossmacro.nix)
