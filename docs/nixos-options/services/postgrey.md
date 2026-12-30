---
title: "services.postgrey"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postgrey"
license: "MIT"
options: 15
---

# services.postgrey

## `services.postgrey.enable`

Whether to run the Postgrey daemon

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.IPv4CIDR`

Strip N bits from IPv4 addresses if lookupBySubnet is true

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
24
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.IPv6CIDR`

Strip N bits from IPv6 addresses if lookupBySubnet is true

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
64
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.autoWhitelist`

Whitelist clients after successful delivery of N messages

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.delay`

Greylist for N seconds

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.greylistAction`

Response status for greylisted messages (see `access(5)`)

**Type:** `string`

**Default:**

```nix
"DEFER_IF_PERMIT"
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.greylistHeader`

Prepend header to greylisted mails; use %%t for seconds delayed due to greylisting, %%v for the version of postgrey, %%d for the date, and %%h for the host

**Type:** `string`

**Default:**

```nix
"X-Greylist: delayed %%t seconds by postgrey-%%v at %%h; %%d"
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.greylistText`

Response status text for greylisted messages; use %%s for seconds left until greylisting is over and %%r for mail domain of recipient

**Type:** `string`

**Default:**

```nix
"Greylisted for %%s seconds"
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.lookupBySubnet`

Strip the last N bits from IP addresses, determined by IPv4CIDR and IPv6CIDR

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.maxAge`

Delete entries from whitelist if they haven't been seen for N days

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
35
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.privacy`

Store data using one-way hash functions (SHA1)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.retryWindow`

Allow N days for the first retry. Use string with appended 'h' to specify time in hours

**Type:** `string or (unsigned integer, meaning >=0)`

**Default:**

```nix
2
```

**Example:**

```nix
"12h"
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.socket`

Socket to bind to

**Type:** `(submodule) or (submodule)`

**Default:**

```nix
{
  mode = "0777";
  path = "/run/postgrey.sock";
}
```

**Example:**

```nix
{
  addr = "127.0.0.1";
  port = 10030;
}
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.whitelistClients`

Client address whitelist files (see `postgrey(8)`)

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)

## `services.postgrey.whitelistRecipients`

Recipient address whitelist files (see `postgrey(8)`)

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/postgrey.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/postgrey.nix)
