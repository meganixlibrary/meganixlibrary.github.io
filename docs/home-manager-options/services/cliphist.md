---
title: "services.cliphist"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/cliphist.html"
license: "MIT"
options: 6
---

# services.cliphist

## `services.cliphist.enable`

Whether to enable cliphist, a clipboard history “manager” for wayland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/cliphist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cliphist.nix)

## `services.cliphist.package`

The cliphist package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cliphist
```

**Declared in:** [home-manager/modules/services/cliphist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cliphist.nix)

## `services.cliphist.allowImages`

Store images in clipboard history.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/cliphist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cliphist.nix)

## `services.cliphist.clipboardPackage`

The wl-clipboard package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wl-clipboard
```

**Declared in:** [home-manager/modules/services/cliphist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cliphist.nix)

## `services.cliphist.extraOptions`

Flags to append to the cliphist command.

**Type:** `list of string`

**Default:**

```nix
[
  "-max-dedupe-search"
  "10"
  "-max-items"
  "500"
]
```

**Declared in:** [home-manager/modules/services/cliphist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cliphist.nix)

## `services.cliphist.systemdTargets`

The systemd targets that will automatically start the cliphist service.

When setting this value to `["sway-session.target"]`, make sure to also enable [`wayland.windowManager.sway.systemd.enable`](../wayland/windowManager/sway.md#waylandwindowmanagerswaysystemdenable), otherwise the service may never be started.

Note: A single string value is deprecated, please use a list.

**Type:** `(list of string) or string`

**Default:**

```nix
[ config.wayland.systemd.target ]
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/services/cliphist.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cliphist.nix)
