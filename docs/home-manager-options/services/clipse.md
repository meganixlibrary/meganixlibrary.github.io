---
title: "services.clipse"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/clipse.html"
license: "MIT"
options: 5
---

# services.clipse

## `services.clipse.enable`

Whether to enable Enable clipse clipboard manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/clipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipse.nix)

## `services.clipse.package`

The clipse package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.clipse
```

**Declared in:** [home-manager/modules/services/clipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipse.nix)

## `services.clipse.settings`

Configuration written to `$XDG_CONFIG_HOME/clipse/config.json`

Please refer to <https://github.com/savedra1/clipse#configuration> for more information.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  allowDuplicates = true;
  maxHistory = 1001;
}
```

**Declared in:** [home-manager/modules/services/clipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipse.nix)

## `services.clipse.systemdTarget`

The systemd target that will automatically start the clipse service.

When setting this value to `"sway-session.target"`, make sure to also enable [`wayland.windowManager.sway.systemd.enable`](../wayland/windowManager/sway.md#waylandwindowmanagerswaysystemdenable), otherwise the service may never be started.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/services/clipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipse.nix)

## `services.clipse.theme`

Configuration written to `$XDG_CONFIG_HOME/clipse/custom_theme.json`.

**Type:** `JSON value or absolute path`

**Default:**

```nix
{
  useCustomTheme = false;
}
```

**Example:**

```nix
{
  useCustomTheme = true;
  DimmedDesc = "#ffffff";
  DimmedTitle = "#ffffff";
  FilteredMatch = "#ffffff";
  NormalDesc = "#ffffff";
  NormalTitle = "#ffffff";
  SelectedDesc = "#ffffff";
  SelectedTitle = "#ffffff";
  SelectedBorder = "#ffffff";
  SelectedDescBorder = "#ffffff";
  TitleFore = "#ffffff";
  Titleback = "#434C5E";
  StatusMsg = "#ffffff";
  PinIndicatorColor = "#ff0000";
};
```

**Declared in:** [home-manager/modules/services/clipse.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipse.nix)
