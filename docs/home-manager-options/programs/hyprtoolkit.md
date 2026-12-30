---
title: "programs.hyprtoolkit"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/hyprtoolkit.html"
license: "MIT"
options: 3
---

# programs.hyprtoolkit

## `programs.hyprtoolkit.enable`

Whether to enable A GUI toolkit for developing applications that run natively on Wayland. It’s specifically made for Hyprland’s needs, but will generally run on any Wayland compositor that supports modern standards. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hyprtoolkit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprtoolkit.nix)

## `programs.hyprtoolkit.package`

The hyprtoolkit package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprtoolkit
```

**Declared in:** [home-manager/modules/programs/hyprtoolkit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprtoolkit.nix)

## `programs.hyprtoolkit.settings`

The configuration written to `$XDG_CONFIG_HOME/hypr/hyprtoolkit.conf`. More options can be found here: <https://wiki.hypr.land/Hypr-Ecosystem/hyprtoolkit/>

**Type:** `Hyprtoolkit configuration values`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  background = "0xFF181818";
  base = "0xFF202020";
  h1_size = 19;
  h2_size = 15;
}
```

**Declared in:** [home-manager/modules/programs/hyprtoolkit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprtoolkit.nix)
