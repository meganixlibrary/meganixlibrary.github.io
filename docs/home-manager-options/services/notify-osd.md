---
title: "services.notify-osd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/notify-osd.html"
license: "MIT"
options: 2
---

# services.notify-osd

## `services.notify-osd.enable`

Whether to enable notify-osd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/notify-osd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/notify-osd.nix)

## `services.notify-osd.package`

The notify-osd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.notify-osd
```

**Declared in:** [home-manager/modules/services/notify-osd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/notify-osd.nix)
