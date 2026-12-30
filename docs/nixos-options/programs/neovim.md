---
title: "programs.neovim"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.neovim"
license: "MIT"
options: 14
---

# programs.neovim

## `programs.neovim.enable`

Whether to enable Neovim.

When enabled through this option, Neovim is wrapped to use a configuration managed by this module. The configuration file in the user's home directory at `~/.config/nvim/init.vim` is no longer loaded by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.package`

The neovim-unwrapped package to use.

**Type:** `package`

**Default:**

```nix
pkgs.neovim-unwrapped
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.configure`

Generate your init file from your list of plugins and custom commands. Neovim will then be wrapped to load `nvim -u /nix/store/«hash»-vimrc`

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  customRC = ''
    " here your custom VimScript configuration goes!
  '';
  customLuaRC = ''
    -- here your custom Lua configuration goes!
  '';
  packages.myVimPackage = with pkgs.vimPlugins; {
    # loaded on launch
    start = [ fugitive ];
    # manually loadable by calling `:packadd $plugin-name`
    opt = [ ];
  };
}
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.defaultEditor`

When enabled, installs neovim and configures neovim to be the default editor using the EDITOR environment variable.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.runtime`

Set of files that have to be linked in `runtime`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "ftplugin/c.vim".text = "setlocal omnifunc=v:lua.vim.lsp.omnifunc"; }
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.runtime.<name>.enable`

Whether this runtime directory should be generated. This option allows specific runtime files to be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.runtime.<name>.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.runtime.<name>.target`

Name of symlink. Defaults to the attribute name.

**Type:** `string`

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.runtime.<name>.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.viAlias`

Symlink `vi` to `nvim` binary.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.vimAlias`

Symlink `vim` to `nvim` binary.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.withNodeJs`

Enable Node provider.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.withPython3`

Enable Python 3 provider.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)

## `programs.neovim.withRuby`

Enable Ruby provider.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/neovim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/neovim.nix)
