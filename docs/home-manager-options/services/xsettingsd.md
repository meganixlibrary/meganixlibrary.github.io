---
title: "services.xsettingsd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/xsettingsd.html"
license: "MIT"
options: 3
---

# services.xsettingsd

## `services.xsettingsd.enable`

Whether to enable xsettingsd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xsettingsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xsettingsd.nix)

## `services.xsettingsd.package`

The xsettingsd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xsettingsd
```

**Declared in:** [home-manager/modules/services/xsettingsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xsettingsd.nix)

## `services.xsettingsd.settings`

Xsettingsd options for configuration file. See <https://github.com/derat/xsettingsd/wiki/Settings> for documentation on these values.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "Net/ThemeName" = "Numix";
  "Xft/Antialias" = true;
  "Xft/Hinting" = true;
  "Xft/RGBA" = "rgb";
}
```

**Declared in:** [home-manager/modules/services/xsettingsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xsettingsd.nix)
