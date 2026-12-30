---
title: "services.mailhog"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mailhog"
license: "MIT"
options: 7
---

# services.mailhog

## `services.mailhog.enable`

Whether to enable MailHog, web and API based SMTP testing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/mailhog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailhog.nix)

## `services.mailhog.apiPort`

Port on which the API endpoint will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8025
```

**Declared in:** [nixos/modules/services/mail/mailhog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailhog.nix)

## `services.mailhog.extraArgs`

List of additional arguments to pass to the MailHog process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/mailhog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailhog.nix)

## `services.mailhog.setSendmail`

Whether to enable set the system sendmail to mailhogs's.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/mailhog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailhog.nix)

## `services.mailhog.smtpPort`

Port on which the SMTP endpoint will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1025
```

**Declared in:** [nixos/modules/services/mail/mailhog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailhog.nix)

## `services.mailhog.storage`

Store mails on disk or in memory.

**Type:** `one of "maildir", "memory"`

**Default:**

```nix
"memory"
```

**Declared in:** [nixos/modules/services/mail/mailhog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailhog.nix)

## `services.mailhog.uiPort`

Port on which the HTTP UI will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8025
```

**Declared in:** [nixos/modules/services/mail/mailhog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailhog.nix)
