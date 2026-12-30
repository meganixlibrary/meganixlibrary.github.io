---
title: "programs.pimsync"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pimsync.html"
license: "MIT"
options: 3
---

# programs.pimsync

## `programs.pimsync.enable`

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

**Declared in:** [home-manager/modules/programs/pimsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pimsync)

## `programs.pimsync.package`

The pimsync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pimsync
```

**Declared in:** [home-manager/modules/programs/pimsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pimsync)

## `programs.pimsync.settings`

Settings to be added to pimsync.conf. See `pimsync.conf(5)`.

**Type:** `anything`

**Default:**

```nix
[
  {
    name = "status_path";
    params = [ "${config.xdg.dataHome}/pimsync/status" ];
  }
]
```

**Declared in:** [home-manager/modules/programs/pimsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pimsync)
