---
title: "services.snapraid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.snapraid"
license: "MIT"
options: 11
---

# services.snapraid

## `services.snapraid.enable`

Whether to enable SnapRAID.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.contentFiles`

SnapRAID content list files.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/var/snapraid.content"
  "/mnt/disk1/snapraid.content"
  "/mnt/disk2/snapraid.content"
]
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.dataDisks`

SnapRAID data disks.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  d1 = "/mnt/disk1/";
  d2 = "/mnt/disk2/";
  d3 = "/mnt/disk3/";
}
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.exclude`

SnapRAID exclude directives.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "*.unrecoverable"
  "/tmp/"
  "/lost+found/"
]
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.extraConfig`

Extra config options for SnapRAID.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  nohidden
  blocksize 256
  hashsize 16
  autosave 500
  pool /pool
''
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.parityFiles`

SnapRAID parity files.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/mnt/diskp/snapraid.parity"
  "/mnt/diskq/snapraid.2-parity"
  "/mnt/diskr/snapraid.3-parity"
  "/mnt/disks/snapraid.4-parity"
  "/mnt/diskt/snapraid.5-parity"
  "/mnt/disku/snapraid.6-parity"
]
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.scrub.interval`

How often to run `snapraid scrub`.

**Type:** `string`

**Default:**

```nix
"Mon *-*-* 02:00:00"
```

**Example:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.scrub.olderThan`

Number of days since data was last scrubbed before it can be scrubbed again.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Example:**

```nix
20
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.scrub.plan`

Percent of the array that should be checked by `snapraid scrub`.

**Type:** `signed integer`

**Default:**

```nix
8
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.sync.interval`

How often to run `snapraid sync`.

**Type:** `string`

**Default:**

```nix
"01:00"
```

**Example:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)

## `services.snapraid.touchBeforeSync`

Whether `snapraid touch` should be run before `snapraid sync`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/snapraid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/snapraid.nix)
