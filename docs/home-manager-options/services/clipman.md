---
title: "services.clipman"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/clipman.html"
license: "MIT"
options: 4
---

# services.clipman

## `services.clipman.enable`

Whether to enable clipman, a simple clipboard manager for Wayland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/clipman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipman.nix)

## `services.clipman.package`

The clipman package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clipman
```

**Declared in:** [home-manager/modules/services/clipman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipman.nix)

## `services.clipman.extraArgs`

Extra arguments to be passed to the clipman executable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--max-items"
  "100"
]
```

**Declared in:** [home-manager/modules/services/clipman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipman.nix)

## `services.clipman.systemdTarget`

The systemd target that will automatically start the clipman service.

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

**Declared in:** [home-manager/modules/services/clipman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipman.nix)
