---
title: "programs.workstyle"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/workstyle.html"
license: "MIT"
options: 6
---

# programs.workstyle

## `programs.workstyle.enable`

Whether to enable Workstyle.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/workstyle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/workstyle.nix)

## `programs.workstyle.package`

The workstyle package to use.

**Type:** `package`

**Default:**

```nix
pkgs.workstyle
```

**Declared in:** [home-manager/modules/programs/workstyle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/workstyle.nix)

## `programs.workstyle.settings`

Configuration for workstyle

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # Config for workstyle
  # Format: "pattern" = "icon";
  # The pattern will be used to match against the application name, class_id or WM_CLASS.
  # The icon will be used to represent that application.
  # Note if multiple patterns are present in the same application name,
  # precedence is given in order of apparition in this file.
  kitty = "T";
  firefox = "B";
  other = {
    fallback_icon = "F";
    deduplicate_icons = false;
    separator = ": ";
  };
}
```

**Declared in:** [home-manager/modules/programs/workstyle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/workstyle.nix)

## `programs.workstyle.systemd.enable`

Whether to enable Workstyle systemd integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/workstyle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/workstyle.nix)

## `programs.workstyle.systemd.debug`

Whether to enable Workstyle debug logs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/workstyle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/workstyle.nix)

## `programs.workstyle.systemd.target`

The systemd target that will automatically start the Workstyle service.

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

**Declared in:** [home-manager/modules/programs/workstyle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/workstyle.nix)
