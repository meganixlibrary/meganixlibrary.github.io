---
title: "services.btrfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.btrfs"
license: "MIT"
options: 4
---

# services.btrfs

## `services.btrfs.autoScrub.enable`

Whether to enable regular btrfs scrub.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/filesystems/btrfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/btrfs.nix)

## `services.btrfs.autoScrub.fileSystems`

List of paths to btrfs filesystems to regularly call `btrfs scrub` on. Defaults to all mount points with btrfs filesystems. Note that if you have filesystems that span multiple devices (e.g. RAID), you should take care to use the same device for any given mount point and let btrfs take care of automatically mounting the rest, in order to avoid scrubbing the same data multiple times.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/"
]
```

**Declared in:** [nixos/modules/tasks/filesystems/btrfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/btrfs.nix)

## `services.btrfs.autoScrub.interval`

Systemd calendar expression for when to scrub btrfs filesystems. The recommended period is a month but could be less (`btrfs-scrub(8)`). See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information on the syntax.

**Type:** `string`

**Default:**

```nix
"monthly"
```

**Example:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/tasks/filesystems/btrfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/btrfs.nix)

## `services.btrfs.autoScrub.limit`

The scrub throughput limit applied on all scrubbed filesystems. The value is bytes per second, and accepts the usual KMGT prefixes.

**Type:** `null or string matching the pattern [0-9]+[KMGT]?`

**Default:**

```nix
null
```

**Example:**

```nix
"100M"
```

**Declared in:** [nixos/modules/tasks/filesystems/btrfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/btrfs.nix)
