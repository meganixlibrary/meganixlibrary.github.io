---
title: "services.wluma"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/wluma.html"
license: "MIT"
options: 5
---

# services.wluma

## `services.wluma.enable`

Whether to enable Enable wluma, a service for automatic brightness adjustment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wluma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wluma.nix)

## `services.wluma.package`

The wluma package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wluma
```

**Declared in:** [home-manager/modules/services/wluma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wluma.nix)

## `services.wluma.settings`

Configuration to use for wluma. See <https://github.com/max-baz/wluma#configuration> for available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  als = {
    iio = {
      path = "";
      thresholds = {
        "0" = "night";
        "20" = "dark";
        "250" = "normal";
        "500" = "bright";
        "80" = "dim";
        "800" = "outdoors";
      };
    };
  };
}
```

**Declared in:** [home-manager/modules/services/wluma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wluma.nix)

## `services.wluma.systemd.enable`

Wluma systemd integration

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wluma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wluma.nix)

## `services.wluma.systemd.target`

The systemd target that will automatically start the Wluma service.

When setting this value to `"sway-session.target"`, make sure to also enable [`wayland.windowManager.sway.systemd.enable`](../wayland/windowManager/sway.md#waylandwindowmanagerswaysystemdenable), otherwise the service may never be started.

**Type:** `null or string`

**Default:**

```nix
config.wayland.systemd.target
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/services/wluma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wluma.nix)
