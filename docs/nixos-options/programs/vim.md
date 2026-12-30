---
title: "programs.vim"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.vim"
license: "MIT"
options: 3
---

# programs.vim

## `programs.vim.enable`

Whether to enable Vi IMproved, an advanced text editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/vim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vim.nix)

## `programs.vim.package`

The vim package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vim
```

**Example:**

```nix
pkgs.vim-full
```

**Declared in:** [nixos/modules/programs/vim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vim.nix)

## `programs.vim.defaultEditor`

Whether to enable vim as the default editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/vim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vim.nix)
