---
title: "programs.bat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.bat"
license: "MIT"
options: 4
---

# programs.bat

## `programs.bat.enable`

Whether to enable `bat`, a [`cat(1)`](https://www.gnu.org/software/coreutils/manual/html_node/cat-invocation.html) clone with wings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/bat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bat.nix)

## `programs.bat.package`

The bat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bat
```

**Declared in:** [nixos/modules/programs/bat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bat.nix)

## `programs.bat.extraPackages`

Extra `bat` scripts to be added to the system configuration.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.bat-extras; [
  batdiff
  batman
  prettybat
];
```

**Declared in:** [nixos/modules/programs/bat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bat.nix)

## `programs.bat.settings`

Parameters to be written to the system-wide `bat` configuration file.

**Type:** `attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  italic-text = "always";
  map-syntax = [
    "*.ino:C++"
    ".ignore:Git Ignore"
  ];
  pager = "less --RAW-CONTROL-CHARS --quit-if-one-screen --mouse";
  paging = "never";
  theme = "TwoDark";
}
```

**Declared in:** [nixos/modules/programs/bat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/bat.nix)
