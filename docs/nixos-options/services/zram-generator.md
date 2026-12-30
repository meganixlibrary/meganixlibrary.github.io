---
title: "services.zram-generator"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zram-generator"
license: "MIT"
options: 3
---

# services.zram-generator

## `services.zram-generator.enable`

Whether to enable Systemd unit generator for zram devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/zram-generator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/zram-generator.nix)

## `services.zram-generator.package`

The zram-generator package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zram-generator
```

**Declared in:** [nixos/modules/services/system/zram-generator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/zram-generator.nix)

## `services.zram-generator.settings`

Configuration for zram-generator, see <https://github.com/systemd/zram-generator> for documentation.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/system/zram-generator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/zram-generator.nix)
