---
title: "programs.hyprpanel"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/hyprpanel.html"
license: "MIT"
options: 4
---

# programs.hyprpanel

## `programs.hyprpanel.enable`

Whether to enable HyprPanel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hyprpanel](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprpanel)

## `programs.hyprpanel.package`

The hyprpanel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hyprpanel
```

**Declared in:** [home-manager/modules/programs/hyprpanel](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprpanel)

## `programs.hyprpanel.settings`

Configuration written to `$XDG_CONFIG_HOME/hyprpanel/config.json`.

See <https://hyprpanel.com/configuration/settings.html#home-manager-module> for the full list of options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
bar.battery.label = true;
bar.bluetooth.label = false;
bar.clock.format = "%H:%M:%S";
bar.layouts = {
  "*" = {
    left = [
      "dashboard"
      "workspaces"
      "media"
    ];
    middle = [ "windowtitle" ];
    right = [
      "volume"
      "network"
      "bluetooth"
      "notifications"
    ];
  };
};
```

**Declared in:** [home-manager/modules/programs/hyprpanel](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprpanel)

## `programs.hyprpanel.systemd.enable`

Whether to enable HyprPanel systemd integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hyprpanel](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprpanel)
