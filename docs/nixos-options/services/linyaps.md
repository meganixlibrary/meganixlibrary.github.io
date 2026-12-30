---
title: "services.linyaps"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.linyaps"
license: "MIT"
options: 4
---

# services.linyaps

## `services.linyaps.enable`

Whether to enable linyaps, a cross-distribution package manager with sandboxed apps and shared runtime.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/linyaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/linyaps.nix)

## `services.linyaps.package`

The linyaps package to use.

**Type:** `package`

**Default:**

```nix
pkgs.linyaps
```

**Declared in:** [nixos/modules/services/desktops/linyaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/linyaps.nix)

## `services.linyaps.boxPackage`

The linyaps-box package to use.

**Type:** `package`

**Default:**

```nix
pkgs.linyaps-box
```

**Declared in:** [nixos/modules/services/desktops/linyaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/linyaps.nix)

## `services.linyaps.webStoreInstallerPackage`

The linyaps-web-store-installer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.linyaps-web-store-installer
```

**Declared in:** [nixos/modules/services/desktops/linyaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/linyaps.nix)
