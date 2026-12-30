---
title: "services.playerctld"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/playerctld.html"
license: "MIT"
options: 2
---

# services.playerctld

## `services.playerctld.enable`

Whether to enable playerctld daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/playerctld.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/playerctld.nix)

## `services.playerctld.package`

The playerctl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.playerctl
```

**Declared in:** [home-manager/modules/services/playerctld.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/playerctld.nix)
