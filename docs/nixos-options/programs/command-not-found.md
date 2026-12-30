---
title: "programs.command-not-found"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.command-not-found"
license: "MIT"
options: 2
---

# programs.command-not-found

## `programs.command-not-found.enable`

Whether interactive shells should show which Nix package (if any) provides a missing command.

See also nix-index and nix-index-database as an alternative for flakes-based systems.

Additionally, having the env var NIX_AUTO_RUN set will automatically run the matching package, and with NIX_AUTO_RUN_INTERACTIVE it will confirm the package before running.

**Type:** `boolean`

**Default:**

```nix
builtins.pathExists config.programs.command-not-found.dbPath
```

**Declared in:** [nixos/modules/programs/command-not-found/command-not-found.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/command-not-found/command-not-found.nix)

## `programs.command-not-found.dbPath`

Absolute path to `programs.sqlite`, which contains mappings from binary names to package names.

If a nixpkgs tarball from https://channels.nixos.org is used as the source of nixpkgs, this file will be provided and this option be set by default.

To use the stateful `programs.sqlite` database, set this option to `/nix/var/nix/profiles/per-user/root/channels/nixos/programs.sqlite`. If you do so, you can update it with `sudo nix-channels --update`.

**Type:** `absolute path`

**Default:**

```nix
pkgs.path + "/programs.sqlite"
```

**Declared in:** [nixos/modules/programs/command-not-found/command-not-found.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/command-not-found/command-not-found.nix)
