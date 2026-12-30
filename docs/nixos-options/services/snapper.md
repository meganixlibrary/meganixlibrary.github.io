---
title: "services.snapper"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.snapper"
license: "MIT"
options: 18
---

# services.snapper

## `services.snapper.cleanupInterval`

Cleanup interval.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"1d"
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs`

Subvolume configuration. Any option mentioned in man:snapper-configs(5) is valid here, even if NixOS doesn't document it.

**Type:** `attribute set of (open submodule of attribute set of ((list of (string without line breaks or quotes)) or boolean or string without line breaks or quotes or signed integer or floating point number))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  home = {
    SUBVOLUME = "/home";
    ALLOW_USERS = [ "alice" ];
    TIMELINE_CREATE = true;
    TIMELINE_CLEANUP = true;
  };
}
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.ALLOW_GROUPS`

List of groups allowed to operate with the config.

Also see the PERMISSIONS section in man:snapper(8).

**Type:** `list of (string without line breaks or quotes)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.ALLOW_USERS`

List of users allowed to operate with the config. "root" is always implicitly included.

Also see the PERMISSIONS section in man:snapper(8).

**Type:** `list of (string without line breaks or quotes)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "alice"
]
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.FSTYPE`

Filesystem type. Only btrfs is stable and tested.

bcachefs support is experimental.

**Type:** `one of "btrfs", "bcachefs"`

**Default:**

```nix
"btrfs"
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.SUBVOLUME`

Path of the subvolume or mount point. This path is a subvolume and has to contain a subvolume named .snapshots. See also man:snapper(8) section PERMISSIONS.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.TIMELINE_CLEANUP`

Defines whether the timeline cleanup algorithm should be run for the config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.TIMELINE_CREATE`

Defines whether hourly snapshots should be created.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.TIMELINE_LIMIT_DAILY`

Limits for timeline cleanup.

**Type:** `unsigned integer, meaning >=0, or string containing either a number or a range`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.TIMELINE_LIMIT_HOURLY`

Limits for timeline cleanup.

**Type:** `unsigned integer, meaning >=0, or string containing either a number or a range`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.TIMELINE_LIMIT_MONTHLY`

Limits for timeline cleanup.

**Type:** `unsigned integer, meaning >=0, or string containing either a number or a range`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.TIMELINE_LIMIT_QUARTERLY`

Limits for timeline cleanup.

**Type:** `unsigned integer, meaning >=0, or string containing either a number or a range`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.TIMELINE_LIMIT_WEEKLY`

Limits for timeline cleanup.

**Type:** `unsigned integer, meaning >=0, or string containing either a number or a range`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.configs.<name>.TIMELINE_LIMIT_YEARLY`

Limits for timeline cleanup.

**Type:** `unsigned integer, meaning >=0, or string containing either a number or a range`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.filters`

Global display difference filter. See man:snapper(8) for more details.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.persistentTimer`

Set the `Persistent` option for the [`systemd.timer(5)`](https://www.freedesktop.org/software/systemd/man/systemd.timer.html) which triggers the snapshot immediately if the last trigger was missed (e.g. if the system was powered down).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.snapshotInterval`

Snapshot interval.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)

## `services.snapper.snapshotRootOnBoot`

Whether to snapshot root on boot

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/snapper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/snapper.nix)
