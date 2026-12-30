---
title: "programs.direnv"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.direnv"
license: "MIT"
options: 15
---

# programs.direnv

## `programs.direnv.enable`

Whether to enable direnv integration. Takes care of both installation and setting up the sourcing of the shell. Additionally enables nix-direnv integration. Note that you need to logout and login for this change to apply .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.enableBashIntegration`

Whether to enable Bash integration .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.enableFishIntegration`

Whether to enable Fish integration .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.enableNushellIntegration`

Whether to enable Nushell integration .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.enableXonshIntegration`

Whether to enable Xonsh integration .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.enableZshIntegration`

Whether to enable Zsh integration .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.package`

The direnv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.direnv
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.angrr.enable`

Whether to enable angrr direnv integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `programs.direnv.angrr.autoUse`

Whether to automatically use angrr before loading .envrc.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/angrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/angrr.nix)

## `programs.direnv.direnvrcExtra`

Extra lines to append to the sourced direnvrc

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  export FOO="foo"
  echo "loaded direnv!"
''
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.loadInNixShell`

Whether to enable loading direnv in `nix-shell` `nix shell` or `nix develop` .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.nix-direnv.enable`

Whether to enable a faster, persistent implementation of use_nix and use_flake, to replace the builtin one .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.nix-direnv.package`

The nix-direnv package to use

**Type:** `package`

**Default:**

```nix
"pkgs.nix-direnv"
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.settings`

Direnv configuration. Refer to `direnv.toml(1)`.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  global = {
    log_format = "-";
    log_filter = "^$";
  };
}
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)

## `programs.direnv.silent`

Whether to enable the hiding of direnv logging .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/direnv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/direnv.nix)
