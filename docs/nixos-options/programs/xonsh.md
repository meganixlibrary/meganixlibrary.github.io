---
title: "programs.xonsh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.xonsh"
license: "MIT"
options: 6
---

# programs.xonsh

## `programs.xonsh.enable`

Whether to configure xonsh as an interactive shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/xonsh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xonsh.nix)

## `programs.xonsh.package`

The xonsh package to use. The argument `extraPackages` of this package will be overridden by the option `programs.xonsh.extraPackages`.

**Type:** `package`

**Default:**

```nix
pkgs.xonsh
```

**Declared in:** [nixos/modules/programs/xonsh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xonsh.nix)

## `programs.xonsh.bashCompletion.enable`

Whether to enable bash completions for xonsh.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/xonsh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xonsh.nix)

## `programs.xonsh.bashCompletion.package`

The bash-completion package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bash-completion
```

**Declared in:** [nixos/modules/programs/xonsh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xonsh.nix)

## `programs.xonsh.config`

Extra text added to the end of `/etc/xonsh/xonshrc`, the system-wide control file for xonsh.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/xonsh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xonsh.nix)

## `programs.xonsh.extraPackages`

Xontribs and extra Python packages to be available in xonsh.

**Type:** `(function that evaluates to a(n) list of package) or (list of package) convertible to it`

**Default:**

```nix
ps: [ ]
```

**Example:**

```nix
ps: with ps; [ numpy xonsh.xontribs.xontrib-vox ]
```

**Declared in:** [nixos/modules/programs/xonsh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xonsh.nix)
