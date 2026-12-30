---
title: "services.poweralertd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/poweralertd.html"
license: "MIT"
options: 3
---

# services.poweralertd

## `services.poweralertd.enable`

Whether to enable the Upower-powered power alertd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/poweralertd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/poweralertd.nix)

## `services.poweralertd.package`

The poweralertd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.poweralertd
```

**Declared in:** [home-manager/modules/services/poweralertd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/poweralertd.nix)

## `services.poweralertd.extraArgs`

Extra command line arguments to pass to poweralertd.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-s"
  "-S"
]
```

**Declared in:** [home-manager/modules/services/poweralertd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/poweralertd.nix)
