---
title: "wayland.systemd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/wayland.html#opt-wayland.systemd.target"
license: "MIT"
options: 1
---

# wayland.systemd

## `wayland.systemd.target`

The systemd target that will automatically start the graphical Wayland services. This option is a generalization of individual `systemd.target` or `systemdTarget`, and affect all Wayland services by default.

When setting this value to `"sway-session.target"`, make sure to also enable [`wayland.windowManager.sway.systemd.enable`](windowManager/sway.md#waylandwindowmanagerswaysystemdenable), otherwise the service may never be started.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/wayland.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/wayland.nix)
