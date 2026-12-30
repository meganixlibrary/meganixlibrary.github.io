---
title: "services.postgresqlBackup"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postgresqlBackup"
license: "MIT"
options: 9
---

# services.postgresqlBackup

## `services.postgresqlBackup.enable`

Whether to enable PostgreSQL dumps.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)

## `services.postgresqlBackup.backupAll`

Backup all databases using pg_dumpall. This option is mutual exclusive to `services.postgresqlBackup.databases`. The resulting backup dump will have the name all.sql.gz. This option is the default if no databases are specified.

**Type:** `boolean`

**Default:**

```nix
services.postgresqlBackup.databases == []
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)

## `services.postgresqlBackup.compression`

The type of compression to use on the generated database dump.

**Type:** `one of "none", "gzip", "zstd"`

**Default:**

```nix
"gzip"
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)

## `services.postgresqlBackup.compressionLevel`

The compression level used when compression is enabled. gzip accepts levels 1 to 9. zstd accepts levels 1 to 19.

**Type:** `integer between 1 and 19 (both inclusive)`

**Default:**

```nix
6
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)

## `services.postgresqlBackup.databases`

List of database names to dump.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)

## `services.postgresqlBackup.location`

Path of directory where the PostgreSQL database dumps will be placed.

**Type:** `absolute path`

**Default:**

```nix
"/var/backup/postgresql"
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)

## `services.postgresqlBackup.pgdumpAllOptions`

Command line options for pg_dumpall. This options is not used if `config.services.postgresqlBackup.backupAll` is disabled.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)

## `services.postgresqlBackup.pgdumpOptions`

Command line options for pg_dump. This options is not used if `config.services.postgresqlBackup.backupAll` is enabled. Note that config.services.postgresqlBackup.backupAll is also active, when no databases where specified.

**Type:** `strings concatenated with " "`

**Default:**

```nix
"-C"
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)

## `services.postgresqlBackup.startAt`

This option defines (see `systemd.time` for format) when the databases should be dumped. The default is to update at 01:15 (at night) every day.

**Type:** `(list of string) or string`

**Default:**

```nix
"*-*-* 01:15:00"
```

**Declared in:** [nixos/modules/services/backup/postgresql-backup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-backup.nix)
