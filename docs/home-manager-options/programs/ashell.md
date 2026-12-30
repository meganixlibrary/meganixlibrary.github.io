---
title: "programs.ashell"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ashell.html"
license: "MIT"
options: 5
---

# programs.ashell

## `programs.ashell.enable`

Whether to enable ashell, a ready to go wayland status bar for hyprland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ashell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ashell.nix)

## `programs.ashell.package`

The ashell package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ashell
```

**Declared in:** [home-manager/modules/programs/ashell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ashell.nix)

## `programs.ashell.settings`

Ashell configuration written to `$XDG_CONFIG_HOME/ashell/config.toml`. For available settings see <https://github.com/MalpenZibo/ashell?tab=readme-ov-file#configuration>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  modules = {
    center = [
      "Window Title"
    ];
    left = [
      "Workspaces"
    ];
    right = [
      "SystemInfo"
      [
        "Clock"
        "Privacy"
        "Settings"
      ]
    ];
  };
  workspaces = {
    visibility_mode = "MonitorSpecific";
  };
}
```

**Declared in:** [home-manager/modules/programs/ashell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ashell.nix)

## `programs.ashell.systemd.enable`

Whether to enable ashell systemd service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ashell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ashell.nix)

## `programs.ashell.systemd.target`

The systemd target that will automatically start ashell.

If you set this to a WM-specific target, make sure that systemd integration for that WM is enabled (for example, [`wayland.windowManager.hyprland.systemd.enable`](../wayland/windowManager.md#waylandwindowmanagerhyprlandsystemdenable)). This is typically true by default.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Example:**

```nix
"hyprland-session.target"
```

**Declared in:** [home-manager/modules/programs/ashell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ashell.nix)
