---
title: "services.arrpc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/arrpc.html"
license: "MIT"
options: 3
---

# services.arrpc

## `services.arrpc.enable`

Whether to enable arrpc.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/arrpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/arrpc.nix)

## `services.arrpc.package`

The arrpc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.arrpc
```

**Declared in:** [home-manager/modules/services/arrpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/arrpc.nix)

## `services.arrpc.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/services/arrpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/arrpc.nix)
