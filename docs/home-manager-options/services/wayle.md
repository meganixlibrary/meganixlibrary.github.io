---
title: "services.wayle"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/wayle.html"
license: "MIT"
options: 4
---

# services.wayle

## `services.wayle.enable`

Whether to enable wayle shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wayle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayle.nix)

## `services.wayle.package`

The wayle package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wayle
```

**Declared in:** [home-manager/modules/services/wayle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayle.nix)

## `services.wayle.autoInstallDependencies`

Whether to automatically install soft dependencies used by wayle that will be required based on your config.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/wayle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayle.nix)

## `services.wayle.settings`

Standard configuration options for wayle.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bar = {
    layout = [
      {
        center = [
          "media"
        ];
        left = [
          "clock"
        ];
        monitor = "*";
        right = [
          "battery"
        ];
      }
    ];
    location = "top";
    rounding = "sm";
    scale = 1;
  };
  modules = {
    clock = {
      format = "%H:%M";
      icon-show = true;
      label-show = true;
    };
  };
  styling = {
    palette = {
      bg = "#16161e";
      fg = "#c0caf5";
      primary = "#7aa2f7";
    };
    theme-provider = "wayle";
  };
}
```

**Declared in:** [home-manager/modules/services/wayle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wayle.nix)
