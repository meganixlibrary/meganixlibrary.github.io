---
title: "services.taler"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.taler"
license: "MIT"
options: 27
---

# services.taler

## `services.taler.exchange.enable`

Whether to enable the GNU Taler exchange.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.package`

The taler-exchange package to use.

**Type:** `package`

**Default:**

```nix
pkgs.taler-exchange
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.debug`

Whether to enable debug logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.denominationConfig`

This option configures the cash denomination for the coins that the exchange offers. For more information, consult the [upstream docs](https://docs.taler.net/taler-exchange-manual.html#coins-denomination-keys).

You can either write these manually or you can use the `taler-harness deployment gen-coin-config` command to generate it.

Warning: Do not modify existing denominations after deployment. Please see the upstream docs for how to safely do that.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
"None, you must set this yourself."
```

**Example:**

```nix
''
  [COIN_KUDOS-n1-t1718140083]
  VALUE = KUDOS:0.1
  DURATION_WITHDRAW = 7 days
  DURATION_SPEND = 2 years
  DURATION_LEGAL = 6 years
  FEE_WITHDRAW = KUDOS:0
  FEE_DEPOSIT = KUDOS:0.1
  FEE_REFRESH = KUDOS:0
  FEE_REFUND = KUDOS:0
  RSA_KEYSIZE = 2048
  CIPHER = RSA
''
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.openFirewall`

Whether to open ports in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.settings`

Configuration options for the taler exchange config file.

For a list of all possible options, please see the man page [`taler-exchange.conf(5)`](https://docs.taler.net/manpages/taler-exchange.conf.5.html)

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.settings.exchange.CURRENCY`

The currency which the exchange will operate with. This cannot be changed later.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.settings.exchange.CURRENCY_ROUND_UNIT`

Smallest amount in this currency that can be transferred using the underlying RTGS. For example: "EUR:0.01" or "JPY:1"

**Type:** `string`

**Default:**

```nix
"0.01 in {option}`CURRENCY`"
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.settings.exchange.DB`

Plugin to use for the database.

**Type:** `value "postgres" (singular enum)`

**Default:**

```nix
"postgres"
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.settings.exchange.MASTER_PUBLIC_KEY`

Used by the exchange to verify information signed by the offline system.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.settings.exchange.PORT`

Port on which the HTTP server listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8081
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.exchange.settings.exchangedb-postgres.CONFIG`

Database connection URI.

**Type:** `non-empty string`

**Default:**

```nix
"postgres:///taler-exchange-httpd"
```

**Declared in:** [nixos/modules/services/finance/taler/exchange.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/exchange.nix)

## `services.taler.includes`

Files to include into the config file using Taler's `@inline@` directive.

This allows including arbitrary INI files, including imperatively managed ones.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/finance/taler/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/module.nix)

## `services.taler.merchant.enable`

Whether to enable the GNU Taler merchant.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.package`

The taler-merchant package to use.

**Type:** `package`

**Default:**

```nix
pkgs.taler-merchant
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.debug`

Whether to enable debug logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.openFirewall`

Whether to open ports in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.settings`

Configuration options for the taler merchant config file.

For a list of all possible options, please see the man page [`taler-merchant.conf(5)`](https://docs.taler.net/manpages/taler-merchant.conf.5.html)

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.settings.merchant.DB`

Plugin to use for the database.

**Type:** `value "postgres" (singular enum)`

**Default:**

```nix
"postgres"
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.settings.merchant.LEGAL_PRESERVATION`

How long to keep data in the database for tax audits after the transaction has completed.

**Type:** `string`

**Default:**

```nix
"10 years"
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.settings.merchant.PORT`

Port on which the HTTP server listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8083
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.settings.merchant.SERVE`

Whether the HTTP server should listen on a UNIX domain socket ("unix") or on a TCP socket ("tcp").

**Type:** `one of "tcp", "unix"`

**Default:**

```nix
"tcp"
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.merchant.settings.merchantdb-postgres.CONFIG`

Database connection URI.

**Type:** `non-empty string`

**Default:**

```nix
"postgres:///taler-merchant-httpd"
```

**Declared in:** [nixos/modules/services/finance/taler/merchant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/merchant.nix)

## `services.taler.runtimeDir`

Runtime directory shared between the taler services.

Crypto helpers put their sockets here for instance and the httpd connects to them.

**Type:** `string`

**Default:**

```nix
"/run/taler-system-runtime/"
```

**Declared in:** [nixos/modules/services/finance/taler/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/module.nix)

## `services.taler.settings`

Global configuration options for the taler config file.

For a list of all possible options, please see the man page [`taler.conf(5)`](https://docs.taler.net/manpages/taler.conf.5.html)

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/finance/taler/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/module.nix)

## `services.taler.settings.taler.CURRENCY`

The currency which taler services will operate with. This cannot be changed later.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/finance/taler/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/module.nix)

## `services.taler.settings.taler.CURRENCY_ROUND_UNIT`

Smallest amount in this currency that can be transferred using the underlying RTGS.

You should probably not touch this.

**Type:** `string`

**Default:**

```nix
"${config.services.taler.settings.taler.CURRENCY}:0.01"
```

**Declared in:** [nixos/modules/services/finance/taler/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/taler/module.nix)
