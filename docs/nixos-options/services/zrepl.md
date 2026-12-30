---
title: "services.zrepl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zrepl"
license: "MIT"
options: 3
---

# services.zrepl

## `services.zrepl.enable`

Whether to enable zrepl.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/zrepl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zrepl.nix)

## `services.zrepl.package`

The zrepl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zrepl
```

**Declared in:** [nixos/modules/services/backup/zrepl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zrepl.nix)

## `services.zrepl.settings`

Configuration for zrepl. See <https://zrepl.github.io/configuration.html> for more information.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/zrepl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zrepl.nix)
