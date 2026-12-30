---
title: "services.mailpit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mailpit"
license: "MIT"
options: 5
---

# services.mailpit

## `services.mailpit.instances`

Configure mailpit instances. The attribute-set values are CLI flags passed to the `mailpit` CLI.

See [upstream docs](https://mailpit.axllent.org/docs/configuration/runtime-options/) for all available options.

**Type:** `attribute set of (open submodule of attribute set of (string or signed integer or boolean))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/mailpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailpit.nix)

## `services.mailpit.instances.<name>.database`

Specify the local database filename to store persistent data. If `null`, a temporary file will be created that will be removed when the application stops. It's recommended to specify a relative path. The database will be written into the service's state directory then.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"mailpit.db"
```

**Declared in:** [nixos/modules/services/mail/mailpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailpit.nix)

## `services.mailpit.instances.<name>.listen`

HTTP bind interface and port for UI.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:8025"
```

**Declared in:** [nixos/modules/services/mail/mailpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailpit.nix)

## `services.mailpit.instances.<name>.max`

Maximum number of emails to keep. If the number is exceeded, old emails will be deleted.

Set to `0` to never prune old emails.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
500
```

**Declared in:** [nixos/modules/services/mail/mailpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailpit.nix)

## `services.mailpit.instances.<name>.smtp`

SMTP bind interface and port.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:1025"
```

**Declared in:** [nixos/modules/services/mail/mailpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/mailpit.nix)
