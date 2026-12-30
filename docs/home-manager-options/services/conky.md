---
title: "services.conky"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/conky.html"
license: "MIT"
options: 3
---

# services.conky

## `services.conky.enable`

Whether to enable Conky, a light-weight system monitor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/conky.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/conky.nix)

## `services.conky.package`

The conky package to use.

**Type:** `package`

**Default:**

```nix
pkgs.conky
```

**Declared in:** [home-manager/modules/services/conky.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/conky.nix)

## `services.conky.extraConfig`

Configuration used by the Conky daemon. Check <https://github.com/brndnmtthws/conky/wiki/Configurations> for options. If not set, the default configuration, as described by `conky --print-config`, will be used.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/conky.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/conky.nix)
