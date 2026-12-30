---
title: "services.ircdHybrid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ircdHybrid"
license: "MIT"
options: 9
---

# services.ircdHybrid

## `services.ircdHybrid.enable`

Whether to enable IRCD.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)

## `services.ircdHybrid.adminEmail`

IRCD server administrator e-mail.

**Type:** `string`

**Default:**

```nix
"<bit-bucket@example.com>"
```

**Example:**

```nix
"<name@domain.tld>"
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)

## `services.ircdHybrid.certificate`

IRCD server SSL certificate. There are some limitations - read manual.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
/root/certificates/irc.pem
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)

## `services.ircdHybrid.description`

IRCD server description.

**Type:** `string`

**Default:**

```nix
"Hybrid-7 IRC server."
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)

## `services.ircdHybrid.extraIPs`

Extra IP's to bind.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)

## `services.ircdHybrid.extraPort`

Extra port to avoid filtering.

**Type:** `string`

**Default:**

```nix
"7117"
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)

## `services.ircdHybrid.rsaKey`

IRCD server RSA key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
/root/certificates/irc.key
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)

## `services.ircdHybrid.serverName`

IRCD server name.

**Type:** `string`

**Default:**

```nix
"hades.arpa"
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)

## `services.ircdHybrid.sid`

IRCD server unique ID in a net of servers.

**Type:** `string`

**Default:**

```nix
"0NL"
```

**Declared in:** [nixos/modules/services/networking/ircd-hybrid/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ircd-hybrid/default.nix)
