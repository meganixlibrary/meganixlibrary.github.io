---
title: "services.kbfs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/kbfs.html"
license: "MIT"
options: 4
---

# services.kbfs

## `services.kbfs.enable`

Whether to enable Keybase File System.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/kbfs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kbfs.nix)

## `services.kbfs.package`

The kbfs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kbfs
```

**Declared in:** [home-manager/modules/services/kbfs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kbfs.nix)

## `services.kbfs.extraFlags`

Additional flags to pass to the Keybase filesystem on launch.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-label kbfs"
  "-mount-type normal"
]
```

**Declared in:** [home-manager/modules/services/kbfs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kbfs.nix)

## `services.kbfs.mountPoint`

Mount point for the Keybase filesystem, relative to `HOME`.

**Type:** `string`

**Default:**

```nix
"keybase"
```

**Declared in:** [home-manager/modules/services/kbfs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kbfs.nix)
