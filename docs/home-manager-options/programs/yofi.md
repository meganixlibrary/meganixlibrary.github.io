---
title: "programs.yofi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/yofi.html"
license: "MIT"
options: 4
---

# programs.yofi

## `programs.yofi.enable`

Whether to enable yofi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/yofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yofi.nix)

## `programs.yofi.package`

The yofi package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.yofi
```

**Declared in:** [home-manager/modules/programs/yofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yofi.nix)

## `programs.yofi.blacklist`

List of .desktop files yofi should ignore.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "firefox"
  "librewolf"
  "com.obsproject.Studio"
  "com.rtosta.zapzap"
  "cups"
  "kitty-open"
  "nvim"
]
```

**Declared in:** [home-manager/modules/programs/yofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yofi.nix)

## `programs.yofi.settings`

Configuration settings for yofi. For all the available options see: <https://github.com/l4l/yofi/wiki/Configuration#main-configuration>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bg_border_color = "0x131411ff";
  bg_color = "0x272822ee";
  corner_radius = "0";
  font_size = 24;
  force_window = false;
  height = 512;
  input_text = {
    bg_color = "0x75715eff";
    font_color = "0xf8f8f2ff";
    margin = "5";
    padding = "1.7 -4";
  };
  width = 400;
}
```

**Declared in:** [home-manager/modules/programs/yofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yofi.nix)
