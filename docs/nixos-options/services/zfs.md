---
title: "services.zfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zfs"
license: "MIT"
options: 26
---

# services.zfs

## `services.zfs.autoReplication.enable`

Whether to enable ZFS snapshot replication.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoReplication.package`

The zfs-replicate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zfs-replicate
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoReplication.followDelete`

Remove remote snapshots that don't have a local correspondent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoReplication.host`

Remote host where snapshots should be sent. `lz4` is expected to be installed on this host.

**Type:** `string`

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoReplication.identityFilePath`

Path to SSH key used to login to host.

**Type:** `absolute path`

**Example:**

```nix
"/home/username/.ssh/id_rsa"
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoReplication.localFilesystem`

Local ZFS filesystem from which snapshots should be sent. Defaults to the attribute name.

**Type:** `string`

**Example:**

```nix
"pool/file/path"
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoReplication.recursive`

Recursively discover snapshots to send.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoReplication.remoteFilesystem`

Remote ZFS filesystem where snapshots should be sent.

**Type:** `string`

**Example:**

```nix
"pool/file/path"
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoReplication.username`

Username used by SSH to login to remote host.

**Type:** `string`

**Example:**

```nix
"username"
```

**Declared in:** [nixos/modules/services/backup/zfs-replication.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/zfs-replication.nix)

## `services.zfs.autoScrub.enable`

Whether to enable periodic scrubbing of ZFS pools.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoScrub.interval`

Systemd calendar expression when to scrub ZFS pools. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"monthly"
```

**Example:**

```nix
"quarterly"
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoScrub.pools`

List of ZFS pools to periodically scrub. If empty, all pools will be scrubbed.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tank"
]
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoScrub.randomizedDelaySec`

Add a randomized delay before each ZFS autoscrub. The delay will be chosen between zero and this value. This value must be a time span in the format specified by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)

**Type:** `string`

**Default:**

```nix
"6h"
```

**Example:**

```nix
"12h"
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoSnapshot.enable`

Enable the (OpenSolaris-compatible) ZFS auto-snapshotting service. Note that you must set the `com.sun:auto-snapshot` property to `true` on all datasets which you wish to auto-snapshot.

You can override a child dataset to use, or not use auto-snapshotting by setting its flag with the given interval: `zfs set com.sun:auto-snapshot:weekly=false DATASET`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoSnapshot.daily`

Number of daily auto-snapshots that you wish to keep.

**Type:** `signed integer`

**Default:**

```nix
7
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoSnapshot.flags`

Flags to pass to the zfs-auto-snapshot command.

Run `zfs-auto-snapshot` (without any arguments) to see available flags.

If it's not too inconvenient for snapshots to have timestamps in UTC, it is suggested that you append `--utc` to the list of default options (see example).

Otherwise, snapshot names can cause name conflicts or apparent time reversals due to daylight savings, timezone or other date/time changes.

**Type:** `string`

**Default:**

```nix
"-k -p"
```

**Example:**

```nix
"-k -p --utc"
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoSnapshot.frequent`

Number of frequent (15-minute) auto-snapshots that you wish to keep.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoSnapshot.hourly`

Number of hourly auto-snapshots that you wish to keep.

**Type:** `signed integer`

**Default:**

```nix
24
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoSnapshot.monthly`

Number of monthly auto-snapshots that you wish to keep.

**Type:** `signed integer`

**Default:**

```nix
12
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.autoSnapshot.weekly`

Number of weekly auto-snapshots that you wish to keep.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.expandOnBoot`

After importing, expand each device in the specified pools.

Set the value to the plain string "all" to expand all pools on boot:

```
services.zfs.expandOnBoot = "all";
```

or set the value to a list of pools to expand the disks of specific pools:

```
services.zfs.expandOnBoot = [ "tank" "dozer" ];
```

**Type:** `one of "disabled", "all" or list of string`

**Default:**

```nix
"disabled"
```

**Example:**

```nix
[
  "tank"
  "dozer"
]
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.trim.enable`

Whether to enable periodic TRIM on all ZFS pools.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.trim.interval`

How often we run trim. For most desktop and server systems a sufficient trimming frequency is once a week.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"weekly"
```

**Example:**

```nix
"daily"
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.trim.randomizedDelaySec`

Add a randomized delay before each ZFS trim. The delay will be chosen between zero and this value. This value must be a time span in the format specified by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)

**Type:** `string`

**Default:**

```nix
"6h"
```

**Example:**

```nix
"12h"
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.zed.enableMail`

Whether to enable ZED's ability to send emails.

**Type:** `boolean`

**Default:**

```nix
config.services.mail.sendmailSetuidWrapper != null
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `services.zfs.zed.settings`

ZFS Event Daemon /etc/zfs/zed.d/zed.rc content

See `zed(8)` for details on ZED and the scripts in /etc/zfs/zed.d to find the possible variables

**Type:** `attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ZED_DEBUG_LOG = "/tmp/zed.debug.log";

  ZED_EMAIL_ADDR = [ "root" ];
  ZED_EMAIL_PROG = "mail";
  ZED_EMAIL_OPTS = "-s '@SUBJECT@' @ADDRESS@";

  ZED_NOTIFY_INTERVAL_SECS = 3600;
  ZED_NOTIFY_VERBOSE = false;

  ZED_USE_ENCLOSURE_LEDS = true;
  ZED_SCRUB_AFTER_RESILVER = false;
}
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)
