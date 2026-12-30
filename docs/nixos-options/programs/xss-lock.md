---
title: "programs.xss-lock"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.xss-lock"
license: "MIT"
options: 3
---

# programs.xss-lock

## `programs.xss-lock.enable`

Whether to enable xss-lock.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/xss-lock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xss-lock.nix)

## `programs.xss-lock.extraOptions`

Additional command-line arguments to pass to `xss-lock`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--ignore-sleep"
]
```

**Declared in:** [nixos/modules/programs/xss-lock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xss-lock.nix)

## `programs.xss-lock.lockerCommand`

Locker to be used with xsslock

**Type:** `strings concatenated with " "`

**Default:**

```nix
"${pkgs.i3lock}/bin/i3lock"
```

**Example:**

```nix
"${pkgs.i3lock-fancy}/bin/i3lock-fancy"
```

**Declared in:** [nixos/modules/programs/xss-lock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xss-lock.nix)
