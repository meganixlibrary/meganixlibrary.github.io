---
title: "services.pimsync"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/pimsync.html"
license: "MIT"
options: 4
---

# services.pimsync

## `services.pimsync.enable`

Whether to enable pimsync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/pimsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pimsync.nix)

## `services.pimsync.package`

The pimsync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pimsync
```

**Declared in:** [home-manager/modules/services/pimsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pimsync.nix)

## `services.pimsync.configFile`

Optional configuration file to use instead of the default file (`$XDG_CONFIG_HOME/pimsync/pimsync.conf`).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/pimsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pimsync.nix)

## `services.pimsync.verbosity`

The verbosity in which pimsync should log.

**Type:** `one of "trace", "debug", "info", "warn", "error"`

**Default:**

```nix
"warn"
```

**Declared in:** [home-manager/modules/services/pimsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pimsync.nix)
