---
title: "services.postfix-tlspol"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postfix-tlspol"
license: "MIT"
options: 10
---

# services.postfix-tlspol

## `services.postfix-tlspol.enable`

Whether to enable postfix-tlspol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.package`

The postfix-tlspol package to use.

**Type:** `package`

**Default:**

```nix
pkgs.postfix-tlspol
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.configurePostfix`

Whether to configure the required settings to use postfix-tlspol in the local Postfix instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.settings`

The postfix-tlspol configuration file as a Nix attribute set.

See the reference documentation for possible options. <https://github.com/Zuplu/postfix-tlspol/blob/main/configs/config.default.yaml>

**Type:** `open submodule of (YAML 1.2 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.settings.dns.address`

IP and port to your DNS resolver.

Uses resolvers from /etc/resolv.conf if unset.

> **Note:** The configured DNS resolver must validate DNSSEC signatures.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1:53"
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.settings.server.address`

Path or address/port where postfix-tlspol binds its socket to.

**Type:** `string`

**Default:**

```nix
"unix:/run/postfix-tlspol/tlspol.sock"
```

**Example:**

```nix
"127.0.0.1:8642"
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.settings.server.cache-file`

Path to the cache file.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/cache/postfix-tlspol/cache.db"
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.settings.server.log-level`

Log level

**Type:** `one of "debug", "info", "warn", "error"`

**Default:**

```nix
"info"
```

**Example:**

```nix
"warn"
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.settings.server.prefetch`

Whether to prefetch DNS records when the TTL of a cached record is about to expire.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)

## `services.postfix-tlspol.settings.server.socket-permissions`

Permissions to the UNIX socket, if configured.

> **Note:** Due to hardening on the systemd unit the socket can never be created world readable/writable.

**Type:** `string` (read only)

**Default:**

```nix
"0660"
```

**Declared in:** [nixos/modules/services/mail/postfix-tlspol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postfix-tlspol.nix)
