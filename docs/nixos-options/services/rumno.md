---
title: "services.rumno"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rumno"
license: "MIT"
options: 3
---

# services.rumno

## `services.rumno.enable`

Whether to enable rumno visual pop-up notification manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/rumno.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rumno.nix)

## `services.rumno.package`

The rumno package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rumno
```

**Declared in:** [nixos/modules/services/misc/rumno.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rumno.nix)

## `services.rumno.extraArgs`

Extra command-line arguments to pass to the rumno daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
  "--config"
  "/etc/rumno/config.toml"
]
```

**Declared in:** [nixos/modules/services/misc/rumno.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rumno.nix)
