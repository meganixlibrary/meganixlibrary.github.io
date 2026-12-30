---
title: "services.tsmBackup"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tsmBackup"
license: "MIT"
options: 4
---

# services.tsmBackup

## `services.tsmBackup.enable`

Whether to enable automatic backups with the IBM Storage Protect (Tivoli Storage Manager, TSM) client. This also enables [`programs.tsmClient.enable`](../programs/tsmClient.md#programstsmclientenable) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/tsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tsm.nix)

## `services.tsmBackup.autoTime`

The backup service will be invoked automatically at the given date/time, which must be in the format described in `systemd.time(5)`. The default `null` disables automatic backups.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"12:00"
```

**Declared in:** [nixos/modules/services/backup/tsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tsm.nix)

## `services.tsmBackup.command`

The actual command passed to the `dsmc` executable to start the backup.

**Type:** `non-empty string`

**Default:**

```nix
"backup"
```

**Example:**

```nix
"incr"
```

**Declared in:** [nixos/modules/services/backup/tsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tsm.nix)

## `services.tsmBackup.servername`

Create a systemd system service `tsm-backup.service` that starts a backup based on the given servername's stanza. Note that this server's `passwdDir` will default to `/var/lib/tsm-backup/password` (but may be overridden); also, the service will use `/var/lib/tsm-backup` as `HOME` when calling `dsmc`.

**Type:** `non-empty string`

**Example:**

```nix
"mainTsmServer"
```

**Declared in:** [nixos/modules/services/backup/tsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tsm.nix)
