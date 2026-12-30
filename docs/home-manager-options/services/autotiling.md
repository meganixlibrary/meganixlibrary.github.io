---
title: "services.autotiling"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/autotiling.html"
license: "MIT"
options: 4
---

# services.autotiling

## `services.autotiling.enable`

Whether to enable enable autotiling service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/autotiling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autotiling.nix)

## `services.autotiling.package`

The autotiling package to use.

**Type:** `package`

**Default:**

```nix
pkgs.autotiling
```

**Declared in:** [home-manager/modules/services/autotiling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autotiling.nix)

## `services.autotiling.extraArgs`

Extra arguments to pass to autotiling.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--workspaces"
  "8"
  "9"
]
```

**Declared in:** [home-manager/modules/services/autotiling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autotiling.nix)

## `services.autotiling.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Declared in:** [home-manager/modules/services/autotiling.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/autotiling.nix)
