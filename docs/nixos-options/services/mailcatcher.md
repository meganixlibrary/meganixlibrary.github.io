---
title: "services.mailcatcher"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mailcatcher"
license: "MIT"
options: 6
---

# services.mailcatcher

## `services.mailcatcher.enable`

Whether to enable MailCatcher, an SMTP server and web interface to locally test outbound emails.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/mailcatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailcatcher.nix)

## `services.mailcatcher.http.ip`

The ip address of the http server.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/mail/mailcatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailcatcher.nix)

## `services.mailcatcher.http.path`

Prefix to all HTTP paths.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/mailcatcher"
```

**Declared in:** [nixos/modules/services/mail/mailcatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailcatcher.nix)

## `services.mailcatcher.http.port`

The port address of the http server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1080
```

**Declared in:** [nixos/modules/services/mail/mailcatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailcatcher.nix)

## `services.mailcatcher.smtp.ip`

The ip address of the smtp server.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/mail/mailcatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailcatcher.nix)

## `services.mailcatcher.smtp.port`

The port address of the smtp server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1025
```

**Declared in:** [nixos/modules/services/mail/mailcatcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailcatcher.nix)
