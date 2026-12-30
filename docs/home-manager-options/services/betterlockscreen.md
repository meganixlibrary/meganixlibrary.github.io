---
title: "services.betterlockscreen"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/betterlockscreen.html"
license: "MIT"
options: 4
---

# services.betterlockscreen

## `services.betterlockscreen.enable`

Whether to enable betterlockscreen, a screen-locker module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/betterlockscreen.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/betterlockscreen.nix)

## `services.betterlockscreen.package`

The betterlockscreen package to use.

**Type:** `package`

**Default:**

```nix
pkgs.betterlockscreen
```

**Declared in:** [home-manager/modules/services/betterlockscreen.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/betterlockscreen.nix)

## `services.betterlockscreen.arguments`

List of arguments appended to `./betterlockscreen --lock [args]`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/betterlockscreen.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/betterlockscreen.nix)

## `services.betterlockscreen.inactiveInterval`

Value used for [`services.screen-locker.inactiveInterval`](screen-locker.md#servicesscreen-lockerinactiveinterval).

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [home-manager/modules/services/betterlockscreen.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/betterlockscreen.nix)
