---
title: "services.realm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.realm"
license: "MIT"
options: 3
---

# services.realm

## `services.realm.enable`

Whether to enable A simple, high performance relay server written in rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/realm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/realm.nix)

## `services.realm.package`

The realm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.realm
```

**Declared in:** [nixos/modules/services/networking/realm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/realm.nix)

## `services.realm.config`

The realm configuration, see <https://github.com/zhboner/realm#overview> for documentation.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/realm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/realm.nix)
