---
title: "services.forgejo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.forgejo"
license: "MIT"
options: 37
---

# services.forgejo

## `services.forgejo.enable`

Whether to enable Forgejo, a software forge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.package`

The forgejo-lts package to use.

**Type:** `package`

**Default:**

```nix
pkgs.forgejo-lts
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.customDir`

Base directory for custom templates and other options.

If [`services.forgejo.useWizard`](#servicesforgejousewizard) is disabled (default), this directory will also hold secrets and the resulting `app.ini` config at runtime.

**Type:** `string`

**Default:**

```nix
"${config.services.forgejo.stateDir}/custom"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.createDatabase`

Whether to create a local database automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"forgejo"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.passwordFile`

A file containing the password corresponding to [`services.forgejo.database.user`](#servicesforgejodatabaseuser).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/forgejo-dbpassword"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.path`

Path to the sqlite3 database file.

**Type:** `string`

**Default:**

```nix
"${config.services.forgejo.stateDir}/data/forgejo.db"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if config.services.forgejo.database.type != "postgresql"
then 3306
else 5432
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.socket`

Path to the unix socket file to use for authentication.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/mysqld/mysqld.sock"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.type`

Database engine to use.

**Type:** `one of "sqlite3", "mysql", "postgres"`

**Default:**

```nix
"sqlite3"
```

**Example:**

```nix
"mysql"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"forgejo"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.dump.enable`

Whether to enable periodic dumps via the [built-in `dump` command](https://forgejo.org/docs/latest/admin/command-line/#dump).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.dump.age`

Age of backup used to decide what files to delete when cleaning. If a file or directory is older than the current time minus the age field, it is deleted.

The format is described in [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html).

**Type:** `string`

**Default:**

```nix
"4w"
```

**Example:**

```nix
"5d"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.dump.backupDir`

Path to the directory where the dump archives will be stored.

**Type:** `string`

**Default:**

```nix
"${config.services.forgejo.stateDir}/dump"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.dump.file`

Filename to be used for the dump. If `null` a default name is chosen by forgejo.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"forgejo-dump"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.dump.interval`

Run a Forgejo dump at this interval. Runs by default at 04:31 every day.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"04:31"
```

**Example:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.dump.type`

Archive format used to store the dump file.

**Type:** `one of "zip", "tar", "tar.sz", "tar.gz", "tar.xz", "tar.bz2", "tar.br", "tar.lz4", "tar.zst"`

**Default:**

```nix
"zip"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.group`

Group under which Forgejo runs.

**Type:** `string`

**Default:**

```nix
"forgejo"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.lfs.enable`

Enables git-lfs support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.lfs.contentDir`

Where to store LFS files.

**Type:** `string`

**Default:**

```nix
"${config.services.forgejo.stateDir}/data/lfs"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.repositoryRoot`

Path to the git repositories.

**Type:** `string`

**Default:**

```nix
"${config.services.forgejo.stateDir}/repositories"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.secrets`

This is a small wrapper over systemd's `LoadCredential`.

It takes the same sections and keys as [`services.forgejo.settings`](#servicesforgejosettings), but the value of each key is a path instead of a string or bool.

The path is then loaded as credential, exported as environment variable and then feed through <https://codeberg.org/forgejo/forgejo/src/branch/forgejo/contrib/environment-to-ini/environment-to-ini.go>.

It does the required environment variable escaping for you.

> **Note:** Keys specified here take priority over the ones in [`services.forgejo.settings`](#servicesforgejosettings)!

**Type:** `open submodule of attribute set of attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  metrics = {
    TOKEN = "/run/keys/forgejo-metrics-token";
  };
  camo = {
    HMAC_KEY = "/run/keys/forgejo-camo-hmac";
  };
  service = {
    HCAPTCHA_SECRET = "/run/keys/forgejo-hcaptcha-secret";
    HCAPTCHA_SITEKEY = "/run/keys/forgejo-hcaptcha-sitekey";
  };
}
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings`

Free-form settings written directly to the `app.ini` configfile file. Refer to <https://forgejo.org/docs/latest/admin/config-cheat-sheet/> for supported values.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DEFAULT = {
    RUN_MODE = "dev";
  };
  "cron.sync_external_users" = {
    RUN_AT_START = true;
    SCHEDULE = "@every 24h";
    UPDATE_EXISTING = true;
  };
  mailer = {
    ENABLED = true;
    PROTOCOL = "sendmail";
    FROM = "do-not-reply@example.org";
    SENDMAIL_PATH = "${pkgs.system-sendmail}/bin/sendmail";
  };
  other = {
    SHOW_FOOTER_VERSION = false;
  };
}
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.log.LEVEL`

General log level.

**Type:** `one of "Trace", "Debug", "Info", "Warn", "Error", "Critical"`

**Default:**

```nix
"Info"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.log.ROOT_PATH`

Root path for log files.

**Type:** `string`

**Default:**

```nix
"${config.services.forgejo.stateDir}/log"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.server.DISABLE_SSH`

Disable external SSH feature.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.server.DOMAIN`

Domain name of your server.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.server.HTTP_ADDR`

Listen address. Must be a path when using a unix socket.

**Type:** `string or absolute path`

**Default:**

```nix
if lib.hasSuffix "+unix" cfg.settings.server.PROTOCOL then "/run/forgejo/forgejo.sock" else "0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.server.HTTP_PORT`

Listen port. Ignored when using a unix socket.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.server.PROTOCOL`

Listen protocol. `+unix` means "over unix", not "in addition to."

**Type:** `one of "http", "https", "fcgi", "http+unix", "fcgi+unix"`

**Default:**

```nix
"http"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.server.ROOT_URL`

Full public URL of Forgejo server.

**Type:** `string`

**Default:**

```nix
"http://${config.services.forgejo.settings.server.DOMAIN}:${toString config.services.forgejo.settings.server.HTTP_PORT}/"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.server.SSH_PORT`

SSH port displayed in clone URL. The option is required to configure a service when the external visible port differs from the local listening port i.e. if port forwarding is used.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
22
```

**Example:**

```nix
2222
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.settings.server.STATIC_ROOT_PATH`

Upper level of template and static files path.

**Type:** `string or absolute path`

**Default:**

```nix
config.services.forgejo.package.data
```

**Example:**

```nix
"/var/lib/forgejo/data"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.stateDir`

Forgejo data directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/forgejo"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.useWizard`

Whether to use the built-in installation wizard instead of declaratively managing the `app.ini` config file in nix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)

## `services.forgejo.user`

User account under which Forgejo runs.

**Type:** `string`

**Default:**

```nix
"forgejo"
```

**Declared in:** [nixos/modules/services/misc/forgejo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/forgejo.nix)
