---
title: "services.tlsrpt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tlsrpt"
license: "MIT"
options: 22
---

# services.tlsrpt

## `services.tlsrpt.enable`

Whether to enable the TLSRPT services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.package`

The tlsrpt-reporter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tlsrpt-reporter
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.collectd.extraFlags`

List of extra flags to pass to the tlsrpt-reportd executable.

See `tlsrpt-collectd(1)` for possible flags.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.collectd.settings`

Flags from `tlsrpt-collectd(1)` as key-value pairs.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.collectd.settings.log_level`

Level of log messages to emit.

**Type:** `one of "debug", "info", "warning", "error", "critical"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.collectd.settings.socketmode`

Permissions on the UNIX socket.

**Type:** `string`

**Default:**

```nix
"0220"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.collectd.settings.socketname`

Path at which the UNIX socket will be created.

**Type:** `absolute path`

**Default:**

```nix
"/run/tlsrpt/collectd.sock"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.collectd.settings.storage`

Storage backend definition.

**Type:** `string`

**Default:**

```nix
"sqlite:///var/lib/tlsrpt/collectd.sqlite"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.configurePostfix`

Whether to configure permissions to allow integration with Postfix.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.fetcher.settings`

Flags from `tlsrpt-fetcher(1)` as key-value pairs.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.fetcher.settings.log_level`

Level of log messages to emit.

**Type:** `one of "debug", "info", "warning", "error", "critical"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.fetcher.settings.storage`

Path to the collectd sqlite database.

**Type:** `string`

**Default:**

```nix
config.services.tlsrpt.collectd.settings.storage
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.extraFlags`

List of extra flags to pass to the tlsrpt-reportd executable.

See `tlsrpt-report(1)` for possible flags.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings`

Flags from `tlsrpt-reportd(1)` as key-value pairs.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings.contact_info`

Contact information embedded into the reports.

**Type:** `string`

**Example:**

```nix
"smtp-tls-reporting@example.com"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings.dbname`

Path to the sqlite database.

**Type:** `string`

**Default:**

```nix
"/var/lib/tlsrpt/reportd.sqlite"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings.fetchers`

Comma-separated list of fetcher programs that retrieve collectd data.

**Type:** `string`

**Default:**

```nix
lib.getExe' cfg.package "tlsrpt-fetcher"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings.http_script`

Call to an HTTPS client, that accepts the URL on the commandline and the request body from stdin.

**Type:** `null or string`

**Default:**

```nix
${lib.getExe pkgs.curl} --silent --header 'Content-Type: application/tlsrpt+gzip' --data-binary @-
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings.log_level`

Level of log messages to emit.

**Type:** `one of "debug", "info", "warning", "error", "critical"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings.organization_name`

Name of the organization sending out the reports.

**Type:** `string`

**Example:**

```nix
"ACME Corp."
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings.sender_address`

Sender address used for reports.

**Type:** `string`

**Example:**

```nix
"noreply@example.com"
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)

## `services.tlsrpt.reportd.settings.sendmail_script`

Path to a sendmail-compatible executable for delivery reports.

**Type:** `null or string`

**Default:**

```nix
if config.services.postfix.enable && config.services.postfix.setSendmail then
  "/run/wrappers/bin/sendmail -i -t -f $${cfg.reportd.settings.sender_address}"
else
  null
```

**Declared in:** [nixos/modules/services/mail/tlsrpt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/tlsrpt.nix)
