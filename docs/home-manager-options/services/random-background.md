---
title: "services.random-background"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/random-background.html"
license: "MIT"
options: 6
---

# services.random-background

## `services.random-background.enable`

Whether to enable random desktop background.

Note, if you are using NixOS and have set up a custom desktop manager session for Home Manager, then the session configuration must have the `bgSupport` option set to `true` or the background image set by this module may be overwritten.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/random-background.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/random-background.nix)

## `services.random-background.enableXinerama`

Will place a separate image per screen when enabled, otherwise a single image will be stretched across all screens.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/random-background.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/random-background.nix)

## `services.random-background.package`

The feh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.feh
```

**Declared in:** [home-manager/modules/services/random-background.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/random-background.nix)

## `services.random-background.display`

Display background images according to this option.

**Type:** `one of "center", "fill", "max", "scale", "tile"`

**Default:**

```nix
"fill"
```

**Declared in:** [home-manager/modules/services/random-background.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/random-background.nix)

## `services.random-background.imageDirectory`

The directory of images from which a background should be chosen. Should be formatted in a way understood by systemd, e.g., '%h' is the home directory.

**Type:** `string`

**Example:**

```nix
"%h/backgrounds"
```

**Declared in:** [home-manager/modules/services/random-background.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/random-background.nix)

## `services.random-background.interval`

The duration between changing background image, set to null to only set background when logging in. Should be formatted as a duration understood by systemd.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1h"
```

**Declared in:** [home-manager/modules/services/random-background.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/random-background.nix)
