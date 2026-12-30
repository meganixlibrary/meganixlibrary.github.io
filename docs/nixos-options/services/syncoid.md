---
title: "services.syncoid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.syncoid"
license: "MIT"
options: 22
---

# services.syncoid

## `services.syncoid.enable`

Whether to enable Syncoid ZFS synchronization service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.package`

The sanoid package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sanoid
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands`

Syncoid commands to run.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "pool/test".target = "root@target:pool/test";
}
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.extraArgs`

Extra syncoid arguments for this command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--sshport 2222"
]
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.localSourceAllow`

Permissions granted for the [`services.syncoid.user`](#servicessyncoiduser) user for local source datasets. See <https://openzfs.github.io/openzfs-docs/man/8/zfs-allow.8.html> for available permissions. Defaults to [`services.syncoid.localSourceAllow`](#servicessyncoidlocalsourceallow) option.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.localTargetAllow`

Permissions granted for the [`services.syncoid.user`](#servicessyncoiduser) user for local target datasets. See <https://openzfs.github.io/openzfs-docs/man/8/zfs-allow.8.html> for available permissions. Make sure to include the `change-key` permission if you send raw encrypted datasets, the `compression` permission if you send raw compressed datasets, and so on. For remote target datasets you'll have to set your remote user permissions by yourself.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.recursive`

Whether to enable the transfer of child datasets.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.recvOptions`

Advanced options to pass to zfs recv. Options are specified without their leading dashes and separated by spaces.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Example:**

```nix
"ux recordsize o compression=lz4"
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.sendOptions`

Advanced options to pass to zfs send. Options are specified without their leading dashes and separated by spaces.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Example:**

```nix
"Lc e"
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.service`

Systemd configuration specific to this syncoid service.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.source`

Source ZFS dataset. Can be either local or remote. Defaults to the attribute name.

**Type:** `string`

**Example:**

```nix
"pool/dataset"
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.sshKey`

SSH private key file to use to login to the remote system. Defaults to [`services.syncoid.sshKey`](#servicessyncoidsshkey) option.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.target`

Target ZFS dataset. Can be either local («pool/dataset») or remote («user@server:pool/dataset»).

**Type:** `string`

**Example:**

```nix
"user@server:pool/dataset"
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commands.<name>.useCommonArgs`

Whether to add the configured common arguments to this command.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.commonArgs`

Arguments to add to every syncoid command, unless disabled for that command. See <https://github.com/jimsalterjrs/sanoid/#syncoid-command-line-options> for available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-sync-snap"
]
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.group`

The group for the service.

**Type:** `string`

**Default:**

```nix
"syncoid"
```

**Example:**

```nix
"backup"
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.interval`

Run syncoid at this interval. The default is to run hourly.

Must be in the format described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html). This is equivalent to adding a corresponding timer unit with `OnCalendar` set to the value given here.

Set to an empty list to avoid starting syncoid automatically.

**Type:** `string or list of string`

**Default:**

```nix
"hourly"
```

**Example:**

```nix
"*-*-* *:15:00"
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.localSourceAllow`

Permissions granted for the [`services.syncoid.user`](#servicessyncoiduser) user for local source datasets. See <https://openzfs.github.io/openzfs-docs/man/8/zfs-allow.8.html> for available permissions.

**Type:** `list of string`

**Default:**

```nix
[
  "bookmark"
  "hold"
  "send"
  "snapshot"
  "destroy"
  "mount"
]
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.localTargetAllow`

Permissions granted for the [`services.syncoid.user`](#servicessyncoiduser) user for local target datasets. See <https://openzfs.github.io/openzfs-docs/man/8/zfs-allow.8.html> for available permissions. Make sure to include the `change-key` permission if you send raw encrypted datasets, the `compression` permission if you send raw compressed datasets, and so on. For remote target datasets you'll have to set your remote user permissions by yourself.

**Type:** `list of string`

**Default:**

```nix
[
  "change-key"
  "compression"
  "create"
  "mount"
  "mountpoint"
  "receive"
  "rollback"
]
```

**Example:**

```nix
[
  "create"
  "mount"
  "receive"
  "rollback"
]
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.service`

Systemd configuration common to all syncoid services.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.sshKey`

SSH private key file to use to login to the remote system. Can be overridden in individual commands.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)

## `services.syncoid.user`

The user for the service. ZFS privilege delegation will be automatically configured for any local pools used by syncoid if this option is set to a user other than root. The user will be given the "hold" and "send" privileges on any pool that has datasets being sent and the "create", "mount", "receive", and "rollback" privileges on any pool that has datasets being received.

**Type:** `string`

**Default:**

```nix
"syncoid"
```

**Example:**

```nix
"backup"
```

**Declared in:** [nixos/modules/services/backup/syncoid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/syncoid.nix)
