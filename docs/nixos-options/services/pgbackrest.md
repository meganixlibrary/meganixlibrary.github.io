---
title: "services.pgbackrest"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pgbackrest"
license: "MIT"
options: 33
---

# services.pgbackrest

## `services.pgbackrest.enable`

Whether to enable pgBackRest.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.annotate`

Options for the 'annotate' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.archive-get`

Options for the 'archive-get' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.archive-push`

Options for the 'archive-push' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.backup`

Options for the 'backup' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.check`

Options for the 'check' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.expire`

Options for the 'expire' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.help`

Options for the 'help' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.info`

Options for the 'info' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.repo-get`

Options for the 'repo-get' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.repo-ls`

Options for the 'repo-ls' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.restore`

Options for the 'restore' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.server`

Options for the 'server' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.server-ping`

Options for the 'server-ping' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.stanza-create`

Options for the 'stanza-create' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.stanza-delete`

Options for the 'stanza-delete' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.stanza-upgrade`

Options for the 'stanza-upgrade' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.start`

Options for the 'start' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.stop`

Options for the 'stop' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.verify`

Options for the 'verify' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.commands.version`

Options for the 'version' command.

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.repos`

An attribute set of repositories as described in: <https://pgbackrest.org/configuration.html#section-repository>

Each repository defaults to set `repo-host` to the attribute's name. The special value "localhost" will unset `repo-host`.

> **Note:** The prefix `repoNNN-` is added automatically. Example: Use `path` instead of `repo1-path`.

**Type:** `attribute set of (open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  localhost.path = "/var/lib/backup";
  "backup.example.com".host-type = "tls";
}
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.repos.<name>.host`

Repository host when operating remotely

**Type:** `null or string`

**Default:**

```nix
name
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.repos.<name>.sftp-host`

SFTP repository host

**Type:** `null or string`

**Default:**

```nix
name
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.repos.<name>.sftp-private-key-file`

SFTP private key file.

The file must be accessible by both the pgbackrest and the postgres users.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.settings`

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All globally available options, i.e. all except stanza options, can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  process-max = 2;
}
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.stanzas`

An attribute set of stanzas as described in: <https://pgbackrest.org/user-guide.html#quickstart/configure-stanza>

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.stanzas.<name>.instances`

An attribute set of database instances as described in: <https://pgbackrest.org/configuration.html#section-stanza>

Each instance defaults to set `pg-host` to the attribute's name. The special value "localhost" will unset `pg-host`.

> **Note:** The prefix `pgNNN-` is added automatically. Example: Use `user` instead of `pg1-user`.

**Type:** `attribute set of (open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  localhost.database = "app";
  "postgres.example.com".port = "5433";
}
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.stanzas.<name>.instances.<name>.host`

PostgreSQL host for operating remotely.

**Type:** `null or string`

**Default:**

```nix
if name == "localhost" then null else name
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.stanzas.<name>.jobs`

Backups jobs to schedule for this stanza as described in: <https://pgbackrest.org/user-guide.html#quickstart/schedule-backup>

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  weekly = { schedule = "Sun, 6:30"; type = "full"; };
  daily = { schedule = "Mon..Sat, 6:30"; type = "diff"; };
}
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.stanzas.<name>.jobs.<name>.schedule`

When or how often the backup should run. Must be in the format described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.stanzas.<name>.jobs.<name>.type`

Backup type as described in: <https://pgbackrest.org/command.html#command-backup/category-command/option-type>

**Type:** `string`

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)

## `services.pgbackrest.stanzas.<name>.settings`

An attribute set of options as described in: <https://pgbackrest.org/configuration.html>

All options can be used. Repository options should be set via [`repos`](#servicespgbackrestrepos) instead. Stanza options should be set via [`instances`](#servicespgbackreststanzasnameinstances) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string or attribute set of string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  process-max = 2;
}
```

**Declared in:** [nixos/modules/services/backup/pgbackrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/pgbackrest.nix)
