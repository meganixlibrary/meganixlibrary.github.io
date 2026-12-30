---
title: "services.postgresql"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postgresql"
license: "MIT"
options: 24
---

# services.postgresql

## `services.postgresql.enable`

Whether to enable PostgreSQL Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.enableJIT`

Whether to enable JIT support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.enableTCPIP`

Whether PostgreSQL should listen on all network interfaces. If disabled, the database can only be accessed via its Unix domain socket or via TCP connections to localhost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.package`

The package being used by postgresql.

**Type:** `package`

**Default:**

```nix
if versionAtLeast config.system.stateVersion "26.11" then
  pkgs.postgresql_18
else if versionAtLeast config.system.stateVersion "25.11" then
  pkgs.postgresql_17
else if versionAtLeast config.system.stateVersion "24.11" then
  pkgs.postgresql_16
else
  pkgs.postgresql_15
```

**Example:**

```nix
pkgs.postgresql_15
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.authentication`

Defines how users authenticate themselves to the server. See the [PostgreSQL documentation for pg_hba.conf](https://www.postgresql.org/docs/current/auth-pg-hba-conf.html) for details on the expected format of this option. By default, peer based authentication will be used for users connecting via the Unix socket, and md5 password authentication will be used for users connecting via TCP. Any added rules will be inserted above the default rules. If you'd like to replace the default rules entirely, you can use `lib.mkForce` in your module.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.checkConfig`

Check the syntax of the configuration file at compile time

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.dataDir`

The data directory for PostgreSQL. If left as the default value this directory will automatically be created before the PostgreSQL server starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/postgresql/${config.services.postgresql.package.psqlSchema}"
```

**Example:**

```nix
"/var/lib/postgresql/15"
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.ensureDatabases`

Ensures that the specified databases exist. This option will never delete existing databases, especially not when the value of this option is changed. This means that databases created once through this option or otherwise have to be removed manually.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "gitea"
  "nextcloud"
]
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.ensureUsers`

Ensures that the specified users exist. The PostgreSQL users will be identified using peer authentication. This authenticates the Unix user with the same name only, and that without the need for a password. This option will never delete existing users or remove DB ownership of databases once granted with `ensureDBOwnership = true;`. This means that this must be cleaned up manually when changing after changing the config in here.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "nextcloud";
  }
  {
    name = "superuser";
    ensureDBOwnership = true;
  }
]
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.ensureUsers.*.ensureClauses`

An attrset of clauses to grant to the user. Under the hood this uses the [ALTER USER syntax](https://www.postgresql.org/docs/current/sql-alteruser.html) for each attrName where the attrValue is true in the attrSet: `ALTER USER user.name WITH attrName`

**Type:** `open submodule of attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  superuser = true;
  createrole = true;
  createdb = true;
  connection_limit = 5;

  # SCRAM-SHA-256 hashed password for "password"
  # Generate hashes using PostgreSQL or a dedicated script rather than storing passwords in plain text.
  password = "SCRAM-SHA-256$4096:SZEJF5Si4QZ6l4fedrZZWQ==$6u3PWVcz+dts+NdpByPIjKa4CaSnoXGG3M2vpo76bVU=:WSZ0iGUCmVtKYVvNX0pFOp/60IgsdJ+90Y67Eun+QE0=";
}
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.ensureUsers.*.ensureDBOwnership`

Grants the user ownership to a database with the same name. This database must be defined manually in [`services.postgresql.ensureDatabases`](#servicespostgresqlensuredatabases).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.ensureUsers.*.name`

Name of the user to ensure.

**Type:** `string`

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.extensions`

List of PostgreSQL extensions to install.

**Type:** `(function that evaluates to a(n) list of absolute path) or (list of absolute path) convertible to it`

**Default:**

```nix
<function>
```

**Example:**

```nix
ps: with ps; [ postgis pg_repack ]
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.finalPackage`

The postgresql package that will effectively be used in the system. It consists of the base package with plugins applied to it.

**Type:** `package` (read only)

**Default:**

```nix
"with config.services.postgresql; package.withPackages extensions"
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.identMap`

Defines the mapping from system users to database users.

See the [auth doc](https://postgresql.org/docs/current/auth-username-maps.html).

There is a default map "postgres" which is used for local peer authentication as the postgres superuser role. For example, to allow the root user to login as the postgres superuser, add:

```
postgres root postgres
```

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  map-name-0 system-username-0 database-username-0
  map-name-1 system-username-1 database-username-1
''
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.initdbArgs`

Additional arguments passed to `initdb` during data dir initialisation.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--data-checksums"
  "--allow-group-access"
]
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.initialScript`

A file containing SQL statements to execute on first startup.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.writeText "init-sql-script" ''
  alter user postgres with password 'myPassword';
'';
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.settings`

PostgreSQL configuration. Refer to <https://www.postgresql.org/docs/current/config-setting.html#CONFIG-SETTING-CONFIGURATION-FILE> for an overview of `postgresql.conf`.

> **Note:** String values will automatically be enclosed in single quotes. Single quotes will be escaped with two single quotes as described by the upstream documentation linked above.

**Type:** `open submodule of attribute set of (boolean or floating point number or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  log_connections = true;
  log_statement = "all";
  logging_collector = true;
  log_disconnections = true;
  log_destination = lib.mkForce "syslog";
}
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.settings.log_line_prefix`

A printf-style string that is output at the beginning of each log line. Upstream default is `'%m [%p] '`, i.e. it includes the timestamp. We do not include the timestamp, because journal has it anyway.

**Type:** `string`

**Default:**

```nix
"[%p] "
```

**Example:**

```nix
"%m [%p] "
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.settings.port`

The port on which PostgreSQL listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.settings.shared_preload_libraries`

List of libraries to be preloaded.

**Type:** `null or (strings concatenated with "," or (list of string) convertible to it)`

**Default:**

```nix
null
```

**Example:**

```nix
[ "auto_explain" "anon" ]
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.systemCallFilter`

Configures the syscall filter for `postgresql.service`. The keys are declarations for `SystemCallFilter` as described in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

The value is a boolean: `true` adds the attribute name to the syscall filter-set, `false` doesn't. This is done to allow downstream configurations to turn off restrictions made here. E.g. with

```nix
{
  services.postgresql.systemCallFilter."~@resources" = false;
}
```

it's possible to remove the restriction on `@resources` (keep in mind that `@system-service` implies `@resources`).

As described in the section for [`services.postgresql.systemCallFilter.<name>.priority`](#servicespostgresqlsystemcallfilternamepriority), the ordering matters. Hence, it's also possible to specify customizations with

```nix
{
  services.postgresql.systemCallFilter = {
    "foobar" = { enable = true; priority = 23; };
  };
}
```

[`services.postgresql.systemCallFilter.<name>.enable`](#servicespostgresqlsystemcallfilternameenable) is the flag whether or not it will be added to the `SystemCallFilter` of `postgresql.service`.

Settings with a higher priority are added after filter settings with a lower priority. Hence, syscall groups with a higher priority can discard declarations with a lower priority.

By default, syscall groups (i.e. attribute names starting with `@`) are added *before* negated groups (i.e. `~@` as prefix) *before* syscall names and negations.

**Type:** `attribute set of ((submodule) or boolean convertible to it)`

**Default:**

```nix
{
  "@system-service" = true;
  "~@privileged" = true;
  "~@resources" = true;
}
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.systemCallFilter.<name>.enable`

Whether to enable ‹name› in postgresql's syscall filter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)

## `services.postgresql.systemCallFilter.<name>.priority`

Set the priority of the system call filter setting. Later declarations override earlier ones, e.g.

```ini
[Service]
SystemCallFilter=~read write
SystemCallFilter=write
```

results in a service where *only* `read` is not allowed.

The ordering in the unit file is controlled by this option: the higher the number, the later it will be added to the filterset.

By default, depending on the prefix a priority is assigned: usually, call-groups (starting with `@`) are used to allow/deny a larger set of syscalls and later on single syscalls are configured for exceptions. Hence, syscall groups and negative groups are placed before individual syscalls by default.

**Type:** `signed integer`

**Default:**

```nix
if hasPrefix "@" name then 500 else if hasPrefix "~@" name then 1000 else 1500
```

**Declared in:** [nixos/modules/services/databases/postgresql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgresql.nix)
