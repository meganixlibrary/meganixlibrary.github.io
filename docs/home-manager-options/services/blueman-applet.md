---
title: "services.blueman-applet"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/blueman-applet.html"
license: "MIT"
options: 3
---

# services.blueman-applet

## `services.blueman-applet.enable`

Whether to enable the Blueman applet.

Note that for the applet to work, the `blueman` service should be enabled system-wide. You can enable it in the system configuration using

```nix
services.blueman.enable = true;
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/blueman-applet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/blueman-applet.nix)

## `services.blueman-applet.package`

The blueman package to use.

**Type:** `package`

**Default:**

```nix
pkgs.blueman
```

**Declared in:** [home-manager/modules/services/blueman-applet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/blueman-applet.nix)

## `services.blueman-applet.systemdTargets`

The systemd targets that will automatically start the blueman applet service.

When setting this value to `["sway-session.target"]`, make sure to also enable [`wayland.windowManager.sway.systemd.enable`](../wayland/windowManager/sway.md#waylandwindowmanagerswaysystemdenable), otherwise the service may never be started.

**Type:** `list of string`

**Default:**

```nix
[
  "graphical-session.target"
]
```

**Example:**

```nix
[
  "sway-session.target"
]
```

**Declared in:** [home-manager/modules/services/blueman-applet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/blueman-applet.nix)
