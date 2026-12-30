---
title: "services.systembus-notify"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/systembus-notify.html"
license: "MIT"
options: 2
---

# services.systembus-notify

## `services.systembus-notify.enable`

Whether to enable systembus-notify - system bus notification daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/systembus-notify.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/systembus-notify.nix)

## `services.systembus-notify.package`

The systembus-notify package to use.

**Type:** `package`

**Default:**

```nix
pkgs.systembus-notify
```

**Declared in:** [home-manager/modules/services/systembus-notify.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/systembus-notify.nix)
