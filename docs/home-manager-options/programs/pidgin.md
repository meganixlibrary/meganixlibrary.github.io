---
title: "programs.pidgin"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pidgin.html"
license: "MIT"
options: 3
---

# programs.pidgin

## `programs.pidgin.enable`

Whether to enable Pidgin messaging client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pidgin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pidgin.nix)

## `programs.pidgin.package`

The pidgin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pidgin
```

**Declared in:** [home-manager/modules/programs/pidgin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pidgin.nix)

## `programs.pidgin.plugins`

Plugins that should be available to Pidgin.

**Type:** `unspecified value`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.pidginPackages.pidgin-otr pkgs.pidginPackages.pidgin-osd ]
```

**Declared in:** [home-manager/modules/programs/pidgin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pidgin.nix)
