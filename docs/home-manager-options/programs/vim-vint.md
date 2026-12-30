---
title: "programs.vim-vint"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vim-vint.html"
license: "MIT"
options: 3
---

# programs.vim-vint

## `programs.vim-vint.enable`

Whether to enable the Vint linter for Vimscript.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vim-vint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim-vint.nix)

## `programs.vim-vint.package`

The vim-vint package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.vim-vint
```

**Declared in:** [home-manager/modules/programs/vim-vint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim-vint.nix)

## `programs.vim-vint.settings`

Configuration written to `$XDG_CONFIG_HOME/.vintrc.yaml`

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/vim-vint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim-vint.nix)
