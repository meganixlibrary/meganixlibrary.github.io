---
title: "services.copyq"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/copyq.html"
license: "MIT"
options: 5
---

# services.copyq

## `services.copyq.enable`

Whether to enable CopyQ, a clipboard manager with advanced features.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/copyq.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/copyq.nix)

## `services.copyq.package`

The copyq package to use.

**Type:** `package`

**Default:**

```nix
pkgs.copyq
```

**Declared in:** [home-manager/modules/services/copyq.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/copyq.nix)

## `services.copyq.forceXWayland`

Force the CopyQ to use the X backend on wayland

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/copyq.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/copyq.nix)

## `services.copyq.settings`

Copyq configuration. Run `copyq config` to list available options.

**Type:** `section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  disable_tray = true;
  hide_main_window = true;
  hide_tabs = true;
  hide_toolbar = true;
  autostart = false;
}
```

**Declared in:** [home-manager/modules/services/copyq.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/copyq.nix)

## `services.copyq.systemdTarget`

The systemd target that will automatically start the CopyQ service.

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

**Declared in:** [home-manager/modules/services/copyq.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/copyq.nix)
