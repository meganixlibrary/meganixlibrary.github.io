---
title: "programs.info"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/info.html"
license: "MIT"
options: 2
---

# programs.info

## `programs.info.enable`

Whether to enable GNU Info.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/info.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/info.nix)

## `programs.info.package`

The texinfo package to use.

**Type:** `package`

**Default:**

```nix
pkgs.texinfoInteractive
```

**Declared in:** [home-manager/modules/programs/info.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/info.nix)
