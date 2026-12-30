---
title: "programs.screen"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.screen"
license: "MIT"
options: 3
---

# programs.screen

## `programs.screen.enable`

Whether to enable screen, a basic terminal multiplexer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/screen.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/screen.nix)

## `programs.screen.package`

The screen package to use.

**Type:** `package`

**Default:**

```nix
pkgs.screen
```

**Declared in:** [nixos/modules/programs/screen.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/screen.nix)

## `programs.screen.screenrc`

The contents of `/etc/screenrc` file

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  defscrollback 10000
  startup_message off
''
```

**Declared in:** [nixos/modules/programs/screen.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/screen.nix)
