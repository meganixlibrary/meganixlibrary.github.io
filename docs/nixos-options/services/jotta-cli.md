---
title: "services.jotta-cli"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jotta-cli"
license: "MIT"
options: 3
---

# services.jotta-cli

## `services.jotta-cli.enable`

Whether to enable Jottacloud Command-line Tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/jotta-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jotta-cli.nix)

## `services.jotta-cli.package`

The jotta-cli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jotta-cli
```

**Declared in:** [nixos/modules/services/networking/jotta-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jotta-cli.nix)

## `services.jotta-cli.options`

Command-line options passed to jottad.

**Type:** `list of string`

**Default:**

```nix
[
  "stdoutlog"
  "datadir"
  "%h/.jottad/"
]
```

**Example:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/jotta-cli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jotta-cli.nix)
