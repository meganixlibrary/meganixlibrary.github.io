---
title: "services.amberol"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/amberol.html"
license: "MIT"
options: 4
---

# services.amberol

## `services.amberol.enable`

Whether to enable Amberol music player as a daemon.

Note, it is necessary to add

```nix
programs.dconf.enable = true;
```

to your system configuration for the daemon to work correctly.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/amberol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/amberol.nix)

## `services.amberol.enableRecoloring`

UI recoloring using the album art.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/amberol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/amberol.nix)

## `services.amberol.package`

The amberol package to use.

**Type:** `package`

**Default:**

```nix
pkgs.amberol
```

**Declared in:** [home-manager/modules/services/amberol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/amberol.nix)

## `services.amberol.replaygain`

ReplayGain mode.

**Type:** `one of "album", "track", "off"`

**Default:**

```nix
"track"
```

**Declared in:** [home-manager/modules/services/amberol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/amberol.nix)
