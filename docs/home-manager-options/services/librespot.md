---
title: "services.librespot"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/librespot.html"
license: "MIT"
options: 5
---

# services.librespot

## `services.librespot.enable`

Whether to enable Librespot (Spotify Connect speaker daemon).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/librespot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/librespot.nix)

## `services.librespot.package`

The librespot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.librespot
```

**Declared in:** [home-manager/modules/services/librespot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/librespot.nix)

## `services.librespot.settings`

Command-line arguments to pass to librespot.

Boolean values render as a flag if true, and nothing if false. Null values are ignored. All other values are rendered as options with an argument.

**Type:** `open submodule of attribute set of (null or boolean or string or signed integer or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/librespot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/librespot.nix)

## `services.librespot.settings.cache`

Path to a directory where files will be cached after downloading.

**Type:** `null or absolute path`

**Default:**

```nix
"$XDG_CACHE_HOME/librespot"
```

**Declared in:** [home-manager/modules/services/librespot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/librespot.nix)

## `services.librespot.settings.system-cache`

Path to a directory where system files (credentials, volume) will be cached.

**Type:** `null or absolute path`

**Default:**

```nix
"$XDG_STATE_HOME/librespot"
```

**Declared in:** [home-manager/modules/services/librespot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/librespot.nix)
