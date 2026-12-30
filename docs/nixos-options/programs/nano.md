---
title: "programs.nano"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nano"
license: "MIT"
options: 5
---

# programs.nano

## `programs.nano.enable`

Whether to enable nano, a small user-friendly console text editor.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nano.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nano.nix)

## `programs.nano.package`

The nano package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nano
```

**Declared in:** [nixos/modules/programs/nano.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nano.nix)

## `programs.nano.defaultEditor`

Whether to enable nano as the default editor.

**Type:** `boolean`

**Default:**

```nix
config.programs.nano.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nano.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nano.nix)

## `programs.nano.nanorc`

The system-wide nano configuration. See `nanorc(5)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  set nowrap
  set tabstospaces
  set tabsize 2
''
```

**Declared in:** [nixos/modules/programs/nano.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nano.nix)

## `programs.nano.syntaxHighlight`

Whether to enable syntax highlight for various languages.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nano.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nano.nix)
