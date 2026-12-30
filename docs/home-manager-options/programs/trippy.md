---
title: "programs.trippy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/trippy.html"
license: "MIT"
options: 4
---

# programs.trippy

## `programs.trippy.enable`

Whether to enable trippy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/trippy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/trippy.nix)

## `programs.trippy.package`

The trippy package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.trippy
```

**Declared in:** [home-manager/modules/programs/trippy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/trippy.nix)

## `programs.trippy.forceUserConfig`

Whatever to force trippy to use user's config through the -c flag. This will prevent certain commands such as 'sudo' ignoring the configured settings. This will only work if you have 'programs.\<shell>.enable' (bash, zsh, fish, ...), depending on your shell.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/trippy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/trippy.nix)

## `programs.trippy.settings`

Configuration settings for trippy. All the available options can be found here: <https://trippy.rs/reference/configuration/>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bindings = {
    toggle-help = "h";
    toggle-help-alt = "?";
    toggle-settings = "s";
    toggle-settings-dns = "3";
    toggle-settings-geoip = "4";
    toggle-settings-trace = "2";
    toggle-settings-tui = "1";
  };
  theme-colors = {
    bg-color = "black";
    border-color = "gray";
    tab-text-color = "green";
    text-color = "gray";
  };
}
```

**Declared in:** [home-manager/modules/programs/trippy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/trippy.nix)
