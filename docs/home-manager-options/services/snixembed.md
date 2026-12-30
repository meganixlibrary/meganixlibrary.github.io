---
title: "services.snixembed"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/snixembed.html"
license: "MIT"
options: 3
---

# services.snixembed

## `services.snixembed.enable`

Whether to enable snixembed: proxy StatusNotifierItems as XEmbedded systemtray-spec icons.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/snixembed.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/snixembed.nix)

## `services.snixembed.package`

The snixembed package to use.

**Type:** `package`

**Default:**

```nix
pkgs.snixembed
```

**Declared in:** [home-manager/modules/services/snixembed.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/snixembed.nix)

## `services.snixembed.beforeUnits`

List of other units that should be started after snixembed.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "safeeyes.service"
]
```

**Declared in:** [home-manager/modules/services/snixembed.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/snixembed.nix)
