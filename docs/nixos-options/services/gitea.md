---
title: "services.gitea"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gitea"
license: "MIT"
options: 54
---

# services.gitea

## `services.gitea.enable`

Enable Gitea Service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.package`

The gitea package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gitea
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.appName`

Application name.

**Type:** `string`

**Default:**

```nix
"gitea: Gitea Service"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.camoHmacKeyFile`

Path to a file containing the camo HMAC key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/gitea/camoHmacKey"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.captcha.enable`

Enables Gitea to display a CAPTCHA challenge on registration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.captcha.requireForExternalRegistration`

Displays a CAPTCHA challenge for users that register externally.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.captcha.requireForLogin`

Displays a CAPTCHA challenge whenever a user logs in.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.captcha.secretFile`

Path to a file containing the CAPTCHA secret key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/gitea/captcha_secret"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.captcha.siteKey`

CAPTCHA site key to use for Gitea.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"my_site_key"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.captcha.type`

The type of CAPTCHA to use for Gitea.

**Type:** `one of "image", "recaptcha", "hcaptcha", "mcaptcha", "cfturnstile"`

**Default:**

```nix
"image"
```

**Example:**

```nix
"recaptcha"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.captcha.url`

CAPTCHA url to use for Gitea. Only relevant for `recaptcha` and `mcaptcha`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://google.com/recaptcha"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.customDir`

Gitea custom directory. Used for config, custom templates and other options.

**Type:** `string`

**Default:**

```nix
"${config.services.gitea.stateDir}/custom"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.createDatabase`

Whether to create a local database automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"gitea"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.password`

The password corresponding to `database.user`. Warning: this is stored in cleartext in the Nix store! Use `database.passwordFile` instead.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.passwordFile`

A file containing the password corresponding to `database.user`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/gitea-dbpassword"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.path`

Path to the sqlite3 database file.

**Type:** `string`

**Default:**

```nix
"${config.services.gitea.stateDir}/data/gitea.db"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if config.services.gitea.database.type != "postgresql"
then 3306
else 5432
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.socket`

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

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.type`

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

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"gitea"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.dump.enable`

Enable a timer that runs gitea dump to generate backup-files of the current gitea database and repositories.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.dump.backupDir`

Path to the dump files.

**Type:** `string`

**Default:**

```nix
"${config.services.gitea.stateDir}/dump"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.dump.file`

Filename to be used for the dump. If `null` a default name is chosen by gitea.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"gitea-dump"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.dump.interval`

Run a gitea dump at this interval. Runs by default at 04:31 every day.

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

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.dump.type`

Archive format used to store the dump file.

**Type:** `one of "zip", "rar", "tar", "sz", "tar.gz", "tar.xz", "tar.bz2", "tar.br", "tar.lz4", "tar.zst"`

**Default:**

```nix
"zip"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.extraConfig`

Configuration lines appended to the generated gitea configuration file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.group`

Group under which gitea runs.

**Type:** `string`

**Default:**

```nix
"gitea"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.incomingMailPasswordFile`

Path to a file containing the IMAP password.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/gitea/incomingmailpw"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.lfs.enable`

Enables git-lfs support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.lfs.contentDir`

Where to store LFS files.

**Type:** `string`

**Default:**

```nix
"${config.services.gitea.stateDir}/data/lfs"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.mailerPasswordFile`

Path to a file containing the SMTP password.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/gitea/mailpw"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.metricsTokenFile`

Path to a file containing the metrics authentication token.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/gitea/metrics_token"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.minioAccessKeyId`

Path to a file containing the S3 Access Key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/gitea_s3_access_key"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.minioSecretAccessKey`

Path to a file containing the S3 Secret Key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/gitea_s3_secret_key"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.repositoryRoot`

Path to the git repositories.

**Type:** `string`

**Default:**

```nix
"${config.services.gitea.stateDir}/repositories"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings`

Gitea configuration. Refer to <https://docs.gitea.io/en-us/config-cheat-sheet/> for details on supported values.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "cron.sync_external_users" = {
    RUN_AT_START = true;
    SCHEDULE = "@every 24h";
    UPDATE_EXISTING = true;
  };
  mailer = {
    ENABLED = true;
    PROTOCOL = "smtp+starttls";
    SMTP_ADDR = "smtp.example.org";
    SMTP_PORT = "587";
    FROM = "Gitea Service <do-not-reply@example.org>";
    USER = "do-not-reply@example.org";
  };
  other = {
    SHOW_FOOTER_VERSION = false;
  };
}
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.log.LEVEL`

General log level.

**Type:** `one of "Trace", "Debug", "Info", "Warn", "Error", "Critical"`

**Default:**

```nix
"Info"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.log.ROOT_PATH`

Root path for log files.

**Type:** `string`

**Default:**

```nix
"${config.services.gitea.stateDir}/log"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.mailer.ENABLED`

Whether to use an email service to send notifications.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.mailer.PROTOCOL`

Which mail server protocol to use.

**Type:** `one of <null>, "smtp", "smtps", "smtp+starttls", "smtp+unix", "sendmail", "dummy"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.mailer.SENDMAIL_PATH`

Path to sendmail binary or script.

**Type:** `string`

**Default:**

```nix
if config.services.gitea.settings.mailer.ENABLED && config.services.gitea.settings.mailer.PROTOCOL == "sendmail" then "/run/wrappers/bin/sendmail" else "sendmail"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.server.DISABLE_SSH`

Disable external SSH feature.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.server.HTTP_ADDR`

Listen address. Must be a path when using a unix socket.

**Type:** `string or absolute path`

**Default:**

```nix
if lib.hasSuffix "+unix" cfg.settings.server.PROTOCOL then "/run/gitea/gitea.sock" else "0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.server.HTTP_PORT`

Listen port. Ignored when using a unix socket.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.server.PROTOCOL`

Listen protocol. `+unix` means "over unix", not "in addition to."

**Type:** `one of "http", "https", "fcgi", "http+unix", "fcgi+unix"`

**Default:**

```nix
"http"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.server.ROOT_URL`

Full public URL of gitea server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.server.SSH_PORT`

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

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.server.STATIC_ROOT_PATH`

Upper level of template and static files path.

**Type:** `string or absolute path`

**Default:**

```nix
config.services.gitea.package.data
```

**Example:**

```nix
"/var/lib/gitea/data"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.service.DISABLE_REGISTRATION`

By default registration is disabled. It can be enabled by setting this option to `false`.

> **Note:** This option is required to be set to `false` for the initial installation and the first registered user will be admin.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.settings.session.COOKIE_SECURE`

Marks session cookies as "secure" as a hint for browsers to only send them via HTTPS. This option is recommend, if gitea is being served over HTTPS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.stateDir`

Gitea data directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/gitea"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)

## `services.gitea.user`

User account under which gitea runs.

**Type:** `string`

**Default:**

```nix
"gitea"
```

**Declared in:** [nixos/modules/services/misc/gitea.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitea.nix)
