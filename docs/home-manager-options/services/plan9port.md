---
title: "services.plan9port"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/plan9port.html"
license: "MIT"
options: 3
---

# services.plan9port

## `services.plan9port.package`

The plan9port package to use.

**Type:** `package`

**Default:**

```nix
pkgs.plan9port
```

**Declared in:** [home-manager/modules/services/plan9port.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/plan9port.nix)

## `services.plan9port.fontsrv.enable`

Whether to enable the Plan 9 file system access to host fonts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/plan9port.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/plan9port.nix)

## `services.plan9port.plumber.enable`

Whether to enable the Plan 9 file system for interprocess messaging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/plan9port.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/plan9port.nix)
