---
title: "services.unclutter"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/unclutter.html"
license: "MIT"
options: 5
---

# services.unclutter

## `services.unclutter.enable`

Whether to enable unclutter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/unclutter.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unclutter.nix)

## `services.unclutter.package`

The unclutter-xfixes package to use.

**Type:** `package`

**Default:**

```nix
pkgs.unclutter-xfixes
```

**Declared in:** [home-manager/modules/services/unclutter.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unclutter.nix)

## `services.unclutter.extraOptions`

More arguments to pass to the unclutter command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "exclude-root"
  "ignore-scrolling"
]
```

**Declared in:** [home-manager/modules/services/unclutter.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unclutter.nix)

## `services.unclutter.threshold`

Minimum number of pixels considered cursor movement.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [home-manager/modules/services/unclutter.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unclutter.nix)

## `services.unclutter.timeout`

Number of seconds before the cursor is marked inactive.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [home-manager/modules/services/unclutter.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unclutter.nix)
