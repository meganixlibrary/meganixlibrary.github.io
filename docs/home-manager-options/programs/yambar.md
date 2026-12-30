---
title: "programs.yambar"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/yambar.html"
license: "MIT"
options: 5
---

# programs.yambar

## `programs.yambar.enable`

Whether to enable Yambar.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/yambar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yambar.nix)

## `programs.yambar.package`

The yambar package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.yambar
```

**Declared in:** [home-manager/modules/programs/yambar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yambar.nix)

## `programs.yambar.settings`

Configuration written to `$XDG_CONFIG_HOME/yambar/config.yml`. See `yambar(5)` for options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
bar = {
  location = "top";
  height = 26;
  background = "00000066";

  right = [
    {
      clock.content = [
        {
          string.text = "{time}";
        }
      ];
    }
  ];
};
```

**Declared in:** [home-manager/modules/programs/yambar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yambar.nix)

## `programs.yambar.systemd.enable`

Whether to enable yambar systemd integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/yambar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yambar.nix)

## `programs.yambar.systemd.target`

The systemd target that will automatically start the yambar service.

When setting this value to `"sway-session.target"`, make sure to also enable [`wayland.windowManager.sway.systemd.enable`](../wayland/windowManager/sway.md#waylandwindowmanagerswaysystemdenable), otherwise the service may never be started.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/programs/yambar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yambar.nix)
