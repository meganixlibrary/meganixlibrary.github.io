---
title: "programs.nh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nh"
license: "MIT"
options: 6
---

# programs.nh

## `programs.nh.enable`

Whether to enable nh, yet another Nix CLI helper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nh.nix)

## `programs.nh.package`

The nh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nh
```

**Declared in:** [nixos/modules/programs/nh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nh.nix)

## `programs.nh.clean.enable`

Whether to enable periodic garbage collection with nh clean all.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nh.nix)

## `programs.nh.clean.dates`

How often cleanup is performed. Passed to systemd.time

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/programs/nh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nh.nix)

## `programs.nh.clean.extraArgs`

Options given to nh clean when the service is run automatically.

See `nh clean all --help` for more information.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
""
```

**Example:**

```nix
"--keep 5 --keep-since 3d"
```

**Declared in:** [nixos/modules/programs/nh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nh.nix)

## `programs.nh.flake`

The string that will be used for the `NH_FLAKE` environment variable.

`NH_FLAKE` is used by nh as the default flake for performing actions, such as `nh os switch`. This behaviour can be overriden per-command with environment variables that will take priority.

- `NH_OS_FLAKE`: will take priority for `nh os` commands.
- `NH_HOME_FLAKE`: will take priority for `nh home` commands.
- `NH_DARWIN_FLAKE`: will take priority for `nh darwin` commands.

The formerly valid `FLAKE` is now deprecated by nh, and will cause hard errors in future releases if `NH_FLAKE` is not set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/nh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nh.nix)
