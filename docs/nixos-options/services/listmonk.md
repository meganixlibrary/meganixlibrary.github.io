---
title: "services.listmonk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.listmonk"
license: "MIT"
options: 18
---

# services.listmonk

## `services.listmonk.enable`

Whether to enable Listmonk, this module assumes a reverse proxy to be set.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.package`

The listmonk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.listmonk
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.createLocally`

Create the PostgreSQL database and database user locally.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.mutableSettings`

Database settings will be reset to the value set in this module if this is not enabled. Enable this if you want to persist changes you have done in the application.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings`

Dynamic settings in the PostgreSQL database, set by a SQL script, see <https://github.com/knadh/listmonk/blob/master/schema.sql#L177-L230> for details.

**Type:** `null or (open submodule of attribute set of ((list of string) or list of attribute set of anything or string or signed integer or boolean))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings."app.notify_emails"`

Administrator emails for system notifications

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings."bounce.mailboxes"`

List of bounce mailboxes

**Type:** `list of (open submodule of list of attribute set of anything)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings.messengers`

List of messengers, see: <https://github.com/knadh/listmonk/blob/master/models/settings.go#L64-L74> for options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings."privacy.domain_blocklist"`

E-mail addresses with these domains are disallowed from subscribing.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings."privacy.exportable"`

List of fields which can be exported through an automatic export request

**Type:** `list of string`

**Default:**

```nix
[
  "profile"
  "subscriptions"
  "campaign_views"
  "link_clicks"
]
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings.smtp`

List of outgoing SMTP servers

**Type:** `list of (open submodule of attribute set of anything)`

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings.smtp.*.enabled`

Whether to enable this SMTP server for listmonk.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings.smtp.*.host`

Hostname for the SMTP server

**Type:** `string`

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings.smtp.*.max_conns`

Maximum number of simultaneous connections, defaults to 1

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings.smtp.*.port`

Port for the SMTP server

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.database.settings.smtp.*.tls_type`

Type of TLS authentication with the SMTP server

**Type:** `one of "none", "STARTTLS", "TLS"`

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.secretFile`

A file containing secrets as environment variables. See <https://listmonk.app/docs/configuration/#environment-variables> for details on supported values.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)

## `services.listmonk.settings`

Static settings set in the config.toml, see <https://github.com/knadh/listmonk/blob/master/config.toml.sample> for details. You can set secrets using the secretFile option with environment variables following <https://listmonk.app/docs/configuration/#environment-variables>.

**Type:** `open submodule of (TOML value)`

**Declared in:** [nixos/modules/services/mail/listmonk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/listmonk.nix)
