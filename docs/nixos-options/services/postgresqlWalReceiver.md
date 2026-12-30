---
title: "services.postgresqlWalReceiver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postgresqlWalReceiver"
license: "MIT"
options: 10
---

# services.postgresqlWalReceiver

## `services.postgresqlWalReceiver.receivers`

PostgreSQL WAL receivers. Stream write-ahead logs from a PostgreSQL server using `pg_receivewal` (formerly `pg_receivexlog`). See [the man page](https://www.postgresql.org/docs/current/app-pgreceivewal.html) for more information.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  main = {
    postgresqlPackage = pkgs.postgresql_15;
    directory = /mnt/pg_wal/main/;
    slot = "main_wal_receiver";
    connection = "postgresql://user@somehost";
  };
}
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.compress`

Enables gzip compression of write-ahead logs, and specifies the compression level (`0` through `9`, `0` being no compression and `9` being best compression). The suffix `.gz` will automatically be added to all filenames.

This option requires PostgreSQL >= 10.

**Type:** `integer between 0 and 9 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.connection`

Specifies parameters used to connect to the server, as a connection string. See [Section 34.1.1 of the PostgreSQL manual](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING) for more information.

Because `pg_receivewal` doesn't connect to any particular database in the cluster, database name in the connection string will be ignored.

**Type:** `string`

**Example:**

```nix
"postgresql://user@somehost"
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.directory`

Directory to write the output to.

**Type:** `absolute path`

**Example:**

```nix
/mnt/pg_wal/main/
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.environment`

Environment variables passed to the service. Usable parameters are listed in [Section 34.14 of the PostgreSQL manual](https://www.postgresql.org/docs/current/libpq-envars.html).

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PGPASSFILE = "/private/passfile";
  PGSSLMODE = "require";
}
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.extraArgs`

A list of extra arguments to pass to the `pg_receivewal` command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-sync"
]
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.postgresqlPackage`

The postgresql package to use.

**Type:** `package`

**Default:**

```nix
pkgs.postgresql
```

**Example:**

```nix
postgresql_15
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.slot`

Require `pg_receivewal` to use an existing replication slot (see [Section 26.2.6 of the PostgreSQL manual](https://www.postgresql.org/docs/current/warm-standby.html#STREAMING-REPLICATION-SLOTS)). When this option is used, `pg_receivewal` will report a flush position to the server, indicating when each segment has been synchronized to disk so that the server can remove that segment if it is not otherwise needed.

When the replication client of `pg_receivewal` is configured on the server as a synchronous standby, then using a replication slot will report the flush position to the server, but only when a WAL file is closed. Therefore, that configuration will cause transactions on the primary to wait for a long time and effectively not work satisfactorily. The option `synchronous` must be specified in addition to make this work correctly.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"some_slot_name"
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.statusInterval`

Specifies the number of seconds between status packets sent back to the server. This allows for easier monitoring of the progress from server. A value of zero disables the periodic status updates completely, although an update will still be sent when requested by the server, to avoid timeout disconnect.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)

## `services.postgresqlWalReceiver.receivers.<name>.synchronous`

Flush the WAL data to disk immediately after it has been received. Also send a status packet back to the server immediately after flushing, regardless of `statusInterval`.

This option should be specified if the replication client of `pg_receivewal` is configured on the server as a synchronous standby, to ensure that timely feedback is sent to the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/postgresql-wal-receiver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/postgresql-wal-receiver.nix)
