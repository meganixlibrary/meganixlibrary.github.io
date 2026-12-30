---
title: "programs.dwl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.dwl"
license: "MIT"
options: 3
---

# programs.dwl

## `programs.dwl.enable`

Whether to enable Dwl is a compact, hackable compositor for Wayland based on wlroots. You can manually launch Dwl by executing "exec dwl" on a TTY. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/dwl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dwl.nix)

## `programs.dwl.package`

The dwl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dwl
```

**Example:**

```nix
# Lets apply bar patch from:
# https://codeberg.org/dwl/dwl-patches/src/branch/main/patches/bar
(pkgs.dwl.override {
  configH = ./dwl-config.h;
}).overrideAttrs (oldAttrs: {
  buildInputs =
    oldAttrs.buildInputs or []
    ++ [
      pkgs.libdrm
      pkgs.fcft
    ];
  patches = oldAttrs.patches or [] ++ [
    ./bar-0.7.patch
  ];
});
```

**Declared in:** [nixos/modules/programs/wayland/dwl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dwl.nix)

## `programs.dwl.extraSessionCommands`

Shell commands executed just before dwl is started.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/wayland/dwl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/dwl.nix)
