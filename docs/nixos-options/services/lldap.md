---
title: "services.lldap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lldap"
license: "MIT"
options: 21
---

# services.lldap

## `services.lldap.enable`

Whether to enable lldap, a lightweight authentication server that provides an opinionated, simplified LDAP interface for authentication.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.package`

The lldap package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lldap
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.database.type`

Database engine to use.

**Type:** `one of "mariadb", "postgresql", "sqlite"`

**Default:**

```nix
"sqlite"
```

**Example:**

```nix
"postgresql"
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.environment`

Environment variables passed to the service. Any config option name prefixed with `LLDAP_` takes priority over the one in the configuration file.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LLDAP_JWT_SECRET_FILE = "/run/lldap/jwt_secret";
  LLDAP_LDAP_USER_PASS_FILE = "/run/lldap/user_password";
}
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) passed to the service.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings`

Free-form settings written directly to the `lldap_config.toml` file. Refer to <https://github.com/lldap/lldap/blob/main/lldap_config.docker_template.toml> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.database_url`

Database URL.

**Type:** `null or string`

**Default:**

```nix
if config.services.lldap.database.createLocally
then
  if cfg.database.type == "sqlite"
  then "sqlite://./users.db?mode=rwc"
  else if cfg.database.type == "postgresql"
  then "postgresql:///lldap?host=/run/postgresql"
  else if cfg.database.type == "mariadb"
  then "mysql://lldap@localhost/lldap?socket=/run/mysqld/mysqld.sock"
else null
```

**Example:**

```nix
"postgres://postgres-user:password@postgres-server/my-database"
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.force_ldap_user_pass_reset`

Force reset of the admin password.

Set this setting to `"always"` to update the admin password when `ldap_user_pass_file` changes. Setting to `"always"` also means any password update in the UI will be overwritten next time the service restarts.

The difference between `true` and `"always"` is the former is intended for a one time fix while the latter is intended for a declarative workflow. In practice, the result is the same: the password gets reset. The only practical difference is the former outputs a warning message while the latter outputs an info message.

**Type:** `boolean or value "always" (singular enum)`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.http_host`

The host address that the HTTP server will be bound to.

**Type:** `string`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.http_port`

The port on which to have the HTTP server, for user login and administration.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
17170
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.http_url`

The public URL of the server, for password reset links.

**Type:** `string`

**Default:**

```nix
"http://localhost"
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.jwt_secret_file`

Path to a file containing the JWT secret.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.ldap_base_dn`

Base DN for LDAP.

**Type:** `string`

**Example:**

```nix
"dc=example,dc=com"
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.ldap_host`

The host address that the LDAP server will be bound to.

**Type:** `string`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.ldap_port`

The port on which to have the LDAP server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3890
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.ldap_user_dn`

Admin username

**Type:** `string`

**Default:**

```nix
"admin"
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.ldap_user_email`

Admin email.

**Type:** `string`

**Default:**

```nix
"admin@example.com"
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.ldap_user_pass`

Password for default admin password.

Unsecure: Use `ldap_user_pass_file` settings instead.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.settings.ldap_user_pass_file`

Path to a file containing the default admin password.

If you want to update the default admin password through this setting, you must set `force_ldap_user_pass_reset` to `true`. Otherwise changing this setting will have no effect unless this is the very first time LLDAP is started and its database is still empty.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)

## `services.lldap.silenceForceUserPassResetWarning`

Disable warning when the admin password is set declaratively with the `ldap_user_pass_file` setting but the `force_ldap_user_pass_reset` is set to `false`.

This can lead to the admin password to drift from the one given declaratively. If that is okay for you and you want to silence the warning, set this option to `true`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/lldap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/lldap.nix)
