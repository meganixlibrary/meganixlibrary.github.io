---
title: "programs.obs-studio"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/obs-studio.html"
license: "MIT"
options: 3
---

# programs.obs-studio

## `programs.obs-studio.enable`

Whether to enable obs-studio.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/obs-studio.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obs-studio.nix)

## `programs.obs-studio.package`

The obs-studio package to use.

**Type:** `package`

**Default:**

```nix
pkgs.obs-studio
```

**Declared in:** [home-manager/modules/programs/obs-studio.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obs-studio.nix)

## `programs.obs-studio.plugins`

Optional OBS plugins.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.obs-studio-plugins.wlrobs ]
```

**Declared in:** [home-manager/modules/programs/obs-studio.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/obs-studio.nix)
