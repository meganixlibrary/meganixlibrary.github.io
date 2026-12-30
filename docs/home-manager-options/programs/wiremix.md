---
title: "programs.wiremix"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/wiremix.html"
license: "MIT"
options: 3
---

# programs.wiremix

## `programs.wiremix.enable`

Whether to enable wiremix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/wiremix.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wiremix.nix)

## `programs.wiremix.package`

The wiremix package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.wiremix
```

**Declared in:** [home-manager/modules/programs/wiremix.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wiremix.nix)

## `programs.wiremix.settings`

Configuration written to `$XDG_CONFIG_HOME/wiremix/wiremix.toml`

See <https://github.com/tsowell/wiremix#configuration> for more information.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mouse = false;
  peaks = "auto";
  theme = "default";
  max_volume_percent = 100.0;
}
```

**Declared in:** [home-manager/modules/programs/wiremix.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wiremix.nix)
