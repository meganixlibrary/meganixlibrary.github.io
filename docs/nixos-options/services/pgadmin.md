---
title: "services.pgadmin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pgadmin"
license: "MIT"
options: 16
---

# services.pgadmin

## `services.pgadmin.enable`

Whether to enable PostgreSQL Admin 4.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.package`

The pgadmin4 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pgadmin4
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.emailServer.enable`

Whether to enable SMTP email server. This is necessary, if you want to use password recovery or change your own password.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.emailServer.address`

SMTP server for email delivery

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.emailServer.passwordFile`

Password for SMTP email account. NOTE: Should be string not a store path, to prevent the password from being world readable

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.emailServer.port`

SMTP server port for email delivery

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
25
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.emailServer.sender`

SMTP server sender email for email delivery. Some servers require this to be a valid email address from that server

**Type:** `string`

**Example:**

```nix
"noreply@example.com"
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.emailServer.useSSL`

Whether to enable SSL for connecting to the SMTP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.emailServer.useTLS`

Whether to enable TLS for connecting to the SMTP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.emailServer.username`

SMTP server username for email delivery

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.initialEmail`

Initial email for the pgAdmin account

**Type:** `string`

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.initialPasswordFile`

Initial password file for the pgAdmin account. Minimum length by default is 6. Please see `services.pgadmin.minimumPasswordLength`. NOTE: Should be string not a store path, to prevent the password from being world readable

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.minimumPasswordLength`

Minimum length of the password

**Type:** `signed integer`

**Default:**

```nix
6
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.openFirewall`

Whether to enable firewall passthrough for pgadmin4.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.port`

Port for pgadmin4 to run on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5050
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)

## `services.pgadmin.settings`

Settings for pgadmin4. [Documentation](https://www.pgadmin.org/docs/pgadmin4/development/config_py.html)

**Type:** `attribute set of ((attribute set of ((list of (signed integer or boolean or string)) or attribute set of (signed integer or boolean or string) or signed integer or boolean or string)) or list of ((list of (signed integer or boolean or string)) or attribute set of (signed integer or boolean or string) or signed integer or boolean or string) or (list of (signed integer or boolean or string)) or attribute set of (signed integer or boolean or string) or signed integer or boolean or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/admin/pgadmin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/pgadmin.nix)
