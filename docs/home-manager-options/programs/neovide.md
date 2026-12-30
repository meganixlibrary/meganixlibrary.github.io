---
title: "programs.neovide"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/neovide.html"
license: "MIT"
options: 3
---

# programs.neovide

## `programs.neovide.enable`

Whether to enable Neovide, No Nonsense Neovim Client in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neovide.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neovide.nix)

## `programs.neovide.package`

The neovide package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.neovide
```

**Declared in:** [home-manager/modules/programs/neovide.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neovide.nix)

## `programs.neovide.settings`

Neovide configuration. For available settings see <https://neovide.dev/config-file.html>. For any option not found will need to be done in your neovim's config instead.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  font = {
    normal = [ ];
    size = 14.0;
  };
  fork = false;
  frame = "full";
  idle = true;
  maximized = false;
  neovim-bin = "/usr/bin/nvim";
  no-multigrid = false;
  srgb = false;
  tabs = true;
  theme = "auto";
  title-hidden = true;
  vsync = true;
  wsl = false;
}
```

**Declared in:** [home-manager/modules/programs/neovide.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neovide.nix)
