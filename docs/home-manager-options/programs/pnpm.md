---
title: "programs.pnpm"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pnpm.html"
license: "MIT"
options: 3
---

# programs.pnpm

## `programs.pnpm.enable`

Whether to enable `pnpm` user config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pnpm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pnpm.nix)

## `programs.pnpm.package`

The pnpm package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.pnpm
```

**Declared in:** [home-manager/modules/programs/pnpm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pnpm.nix)

## `programs.pnpm.pnpmHome`

The pnpm home directory. This sets `PNPM_HOME`, which controls the default locations of pnpm's package store, globally installed packages, and global executables.

**Type:** `string`

**Default:**

```nix
if config.xdg.enable then
  "${config.xdg.dataHome}/pnpm"
else if pkgs.stdenv.hostPlatform.isDarwin then
  "${config.home.homeDirectory}/Library/pnpm"
else
  "${config.home.homeDirectory}/.local/share/pnpm"
```

**Example:**

```nix
${config.home.homeDirectory}/.pnpm
```

**Declared in:** [home-manager/modules/programs/pnpm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pnpm.nix)
