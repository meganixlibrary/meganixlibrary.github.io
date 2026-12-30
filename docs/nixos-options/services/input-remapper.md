---
title: "services.input-remapper"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.input-remapper"
license: "MIT"
options: 4
---

# services.input-remapper

## `services.input-remapper.enable`

Whether to enable input-remapper, an easy to use tool to change the mapping of your input device buttons.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/input-remapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/input-remapper.nix)

## `services.input-remapper.enableUdevRules`

Whether to enable udev rules added by input-remapper to handle hotplugged devices. Currently disabled by default due to <https://github.com/sezanzeb/input-remapper/issues/140>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/input-remapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/input-remapper.nix)

## `services.input-remapper.package`

The input-remapper package to use.

**Type:** `package`

**Default:**

```nix
pkgs.input-remapper
```

**Declared in:** [nixos/modules/services/misc/input-remapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/input-remapper.nix)

## `services.input-remapper.serviceWantedBy`

Specifies the WantedBy setting for the input-remapper service.

**Type:** `list of string`

**Default:**

```nix
[
  "graphical.target"
]
```

**Example:**

```nix
[
  "multi-user.target"
]
```

**Declared in:** [nixos/modules/services/misc/input-remapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/input-remapper.nix)
