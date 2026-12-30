---
title: "services.blocky"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.blocky"
license: "MIT"
options: 4
---

# services.blocky

## `services.blocky.enable`

Whether to enable blocky, a fast and lightweight DNS proxy as ad-blocker for local network with many features.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/blocky.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blocky.nix)

## `services.blocky.enableConfigCheck`

Whether to enable checking the config during build time.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/blocky.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blocky.nix)

## `services.blocky.package`

The blocky package to use.

**Type:** `package`

**Default:**

```nix
pkgs.blocky
```

**Declared in:** [nixos/modules/services/networking/blocky.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blocky.nix)

## `services.blocky.settings`

Blocky configuration. Refer to <https://0xerr0r.github.io/blocky/configuration/> for details on supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/blocky.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blocky.nix)
