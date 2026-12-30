---
title: "services.opendkim"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opendkim"
license: "MIT"
options: 9
---

# services.opendkim

## `services.opendkim.enable`

Whether to enable OpenDKIM sender authentication system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)

## `services.opendkim.configFile`

Additional opendkim configuration as a file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)

## `services.opendkim.domains`

Local domains set (see `opendkim(8)` for more information on datasets). Messages from them are signed, not verified.

**Type:** `string`

**Default:**

```nix
"csl:${config.networking.hostName}"
```

**Example:**

```nix
"csl:example.com,mydomain.net"
```

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)

## `services.opendkim.group`

Group for the daemon.

**Type:** `string`

**Default:**

```nix
"opendkim"
```

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)

## `services.opendkim.keyPath`

The path that opendkim should put its generated private keys into. The DNS settings will be found in this directory with the name selector.txt.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/opendkim/keys"
```

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)

## `services.opendkim.selector`

Selector to use when signing.

**Type:** `string`

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)

## `services.opendkim.settings`

Additional opendkim configuration

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)

## `services.opendkim.socket`

Socket which is used for communication with OpenDKIM.

**Type:** `string`

**Default:**

```nix
"local:/run/opendkim/opendkim.sock"
```

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)

## `services.opendkim.user`

User for the daemon.

**Type:** `string`

**Default:**

```nix
"opendkim"
```

**Declared in:** [nixos/modules/services/mail/opendkim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/opendkim.nix)
