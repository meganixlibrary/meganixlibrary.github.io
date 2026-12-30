---
title: "services.volnoti"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/volnoti.html"
license: "MIT"
options: 2
---

# services.volnoti

## `services.volnoti.enable`

Whether to enable Volnoti volume HUD daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/volnoti.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/volnoti.nix)

## `services.volnoti.package`

The volnoti package to use.

**Type:** `package`

**Default:**

```nix
pkgs.volnoti
```

**Declared in:** [home-manager/modules/services/volnoti.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/volnoti.nix)
