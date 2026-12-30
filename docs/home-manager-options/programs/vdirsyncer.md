---
title: "programs.vdirsyncer"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vdirsyncer.html"
license: "MIT"
options: 3
---

# programs.vdirsyncer

## `programs.vdirsyncer.enable`

Whether to enable vdirsyncer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vdirsyncer](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer)

## `programs.vdirsyncer.package`

The vdirsyncer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vdirsyncer
```

**Declared in:** [home-manager/modules/programs/vdirsyncer](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer)

## `programs.vdirsyncer.statusPath`

A directory where vdirsyncer will store some additional data for the next sync.

For more information, see the [vdirsyncer manual](https://vdirsyncer.pimutils.org/en/stable/config.html#general-section).

**Type:** `string`

**Default:**

```nix
"$XDG_DATA_HOME/vdirsyncer/status"
```

**Declared in:** [home-manager/modules/programs/vdirsyncer](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vdirsyncer)
