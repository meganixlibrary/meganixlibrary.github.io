---
title: "services.megasync"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/megasync.html"
license: "MIT"
options: 3
---

# services.megasync

## `services.megasync.enable`

Whether to enable Megasync client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/megasync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/megasync.nix)

## `services.megasync.package`

The megasync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.megasync
```

**Declared in:** [home-manager/modules/services/megasync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/megasync.nix)

## `services.megasync.forceWayland`

Force Megasync to run on wayland

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/megasync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/megasync.nix)
