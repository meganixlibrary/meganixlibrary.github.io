---
title: "programs.vim"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vim.html"
license: "MIT"
options: 7
---

# programs.vim

## `programs.vim.enable`

Whether to enable Vim.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim.nix)

## `programs.vim.package`

Resulting customized vim package

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/programs/vim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim.nix)

## `programs.vim.packageConfigurable`

The vim-full package to use. Vim package to customize

**Type:** `package`

**Default:**

```nix
pkgs.vim-full
```

**Example:**

```nix
pkgs.vim
```

**Declared in:** [home-manager/modules/programs/vim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim.nix)

## `programs.vim.defaultEditor`

Whether to configure `vim` as the default editor using the `EDITOR` and `VISUAL` environment variables.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim.nix)

## `programs.vim.extraConfig`

Custom .vimrc lines

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  set nocompatible
  set nobackup
''
```

**Declared in:** [home-manager/modules/programs/vim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim.nix)

## `programs.vim.plugins`

List of vim plugins to install. To get a list of supported plugins run: `nix-env -f '<nixpkgs>' -qaP -A vimPlugins`.

**Type:** `list of package`

**Default:**

```nix
[
  <derivation vimplugin-vim-sensible-2.0-unstable-2024-06-08>
]
```

**Example:**

```nix
[ pkgs.vimPlugins.YankRing-vim ]
```

**Declared in:** [home-manager/modules/programs/vim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim.nix)

## `programs.vim.settings`

At attribute set of Vim settings. The attribute names and corresponding values must be among the following supported options.

- `background`

  one of "dark", "light"

- `backupdir`

  list of string

- `copyindent`

  boolean

- `directory`

  list of string

- `expandtab`

  boolean

- `hidden`

  boolean

- `history`

  signed integer

- `ignorecase`

  boolean

- `modeline`

  boolean

- `mouse`

  one of "n", "v", "i", "c", "h", "a", "r"

- `mousefocus`

  boolean

- `mousehide`

  boolean

- `mousemodel`

  one of "extend", "popup", "popup_setpos"

- `number`

  boolean

- `relativenumber`

  boolean

- `shiftwidth`

  signed integer

- `smartcase`

  boolean

- `tabstop`

  signed integer

- `undodir`

  list of string

- `undofile`

  boolean

See the Vim documentation for detailed descriptions of these options. Use [`programs.vim.extraConfig`](#programsvimextraconfig) to manually set any options not listed above.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  background = "dark";
  expandtab = true;
  history = 1000;
}
```

**Declared in:** [home-manager/modules/programs/vim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vim.nix)
