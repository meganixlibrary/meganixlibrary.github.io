---
title: "programs.zapzap"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/zapzap.html"
license: "MIT"
options: 3
---

# programs.zapzap

## `programs.zapzap.enable`

Whether to enable zapzap.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zapzap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zapzap.nix)

## `programs.zapzap.package`

The zapzap package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.zapzap
```

**Declared in:** [home-manager/modules/programs/zapzap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zapzap.nix)

## `programs.zapzap.settings`

Configuration settings for zapzap. All the available options can be found by changing the settings from the GUI and looking at \$XDG_CONFIG_HOME/ZapZap/ZapZap.conf.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  notification = {
    donation_message = true;
  };
  system = {
    scale = 150;
    theme = "dark";
    wayland = true;
  };
  website = {
    open_page = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/zapzap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zapzap.nix)
