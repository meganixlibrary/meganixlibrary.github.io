---
title: "services.gammu-smsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gammu-smsd"
license: "MIT"
options: 22
---

# services.gammu-smsd

## `services.gammu-smsd.enable`

Whether to enable gammu-smsd daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.files.errorSMSPath`

Where SMSes with error in transmission is placed

**Type:** `absolute path`

**Default:**

```nix
"/var/spool/sms/error/"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.files.inboxPath`

Where the received SMSes are stored

**Type:** `absolute path`

**Default:**

```nix
"/var/spool/sms/inbox/"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.files.outboxPath`

Where SMSes to be sent should be placed

**Type:** `absolute path`

**Default:**

```nix
"/var/spool/sms/outbox/"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.files.sentSMSPath`

Where the transmitted SMSes are placed

**Type:** `absolute path`

**Default:**

```nix
"/var/spool/sms/sent/"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.service`

Service to use to store sms data.

**Type:** `one of "null", "files", "sql"`

**Default:**

```nix
"null"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.sql.database`

Database name to store sms data

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.sql.driver`

DB driver to use

**Type:** `one of "native_mysql", "native_pgsql", "odbc", "dbi"`

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.sql.host`

Database server address

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.sql.password`

User password used for connection to the database

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.sql.sqlDialect`

SQL dialect to use (odbc driver only)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.backend.sql.user`

User name used for connection to the database

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.device.connection`

Protocol which will be used to talk to the phone

**Type:** `string`

**Default:**

```nix
"at"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.device.group`

Owner group of the device

**Type:** `string`

**Default:**

```nix
"root"
```

**Example:**

```nix
"dialout"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.device.path`

Device node or address of the phone

**Type:** `absolute path`

**Example:**

```nix
"/dev/ttyUSB2"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.device.pin`

PIN code for the simcard

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.device.synchronizeTime`

Whether to set time from computer to the phone during starting connection

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.extraConfig.gammu`

Extra config lines to be added into \[gammu\] section

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.extraConfig.smsd`

Extra config lines to be added into \[smsd\] section

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.log.file`

Path to file where information about communication will be stored

**Type:** `string`

**Default:**

```nix
"syslog"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.log.format`

Determines what will be logged to the LogFile

**Type:** `one of "nothing", "text", "textall", "textalldate", "errors", "errorsdate", "binary"`

**Default:**

```nix
"errors"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)

## `services.gammu-smsd.user`

User that has access to the device

**Type:** `string`

**Default:**

```nix
"smsd"
```

**Declared in:** [nixos/modules/services/misc/gammu-smsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gammu-smsd.nix)
