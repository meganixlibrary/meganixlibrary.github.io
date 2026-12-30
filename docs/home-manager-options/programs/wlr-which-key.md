---
title: "programs.wlr-which-key"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/wlr-which-key.html"
license: "MIT"
options: 4
---

# programs.wlr-which-key

## `programs.wlr-which-key.enable`

Whether to enable wlr-which-key, a keymap manager for wlroots-based compositors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/wlr-which-key.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlr-which-key.nix)

## `programs.wlr-which-key.package`

The wlr-which-key package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.wlr-which-key
```

**Declared in:** [home-manager/modules/programs/wlr-which-key.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlr-which-key.nix)

## `programs.wlr-which-key.extraMenus`

Additional named menu configurations, each written to `$XDG_CONFIG_HOME/wlr-which-key/<name>.yaml`. These can be launched with `wlr-which-key <name>.yaml`.

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  apps = {
    anchor = "bottom-left";
    menu = [
      { key = "f"; desc = "Firefox"; cmd = "firefox"; }
      { key = "v"; desc = "Vesktop"; cmd = "vesktop"; }
      { key = "q"; desc = "Qutebrowser"; cmd = "qutebrowser"; }
    ];
  };
  power = {
    menu = [
      { key = "s"; desc = "Sleep"; cmd = "systemctl suspend"; }
      { key = "r"; desc = "Reboot"; cmd = "reboot"; }
      { key = "o"; desc = "Off"; cmd = "poweroff"; }
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/wlr-which-key.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlr-which-key.nix)

## `programs.wlr-which-key.settings`

Main wlr-which-key configuration written to `$XDG_CONFIG_HOME/wlr-which-key/config.yaml`.

See <https://github.com/MaxVerevkin/wlr-which-key#configuration> for the full list of options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  font = "JetBrainsMono Nerd Font 12";
  background = "#282828d0";
  color = "#fbf1c7";
  border = "#8ec07c";
  separator = " ➜ ";
  border_width = 2;
  corner_r = 10;
  padding = 15;
  rows_per_column = 5;
  column_padding = 25;
  anchor = "center";
  margin_right = 0;
  margin_bottom = 0;
  margin_left = 0;
  margin_top = 0;
  menu = [
    {
      key = "p";
      desc = "Power";
      submenu = [
        { key = "s"; desc = "Sleep"; cmd = "systemctl suspend"; }
        { key = "r"; desc = "Reboot"; cmd = "reboot"; }
        { key = "o"; desc = "Off"; cmd = "poweroff"; }
      ];
    }
  ];
}
```

**Declared in:** [home-manager/modules/programs/wlr-which-key.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlr-which-key.nix)
