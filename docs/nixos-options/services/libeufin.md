---
title: "services.libeufin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.libeufin"
license: "MIT"
options: 31
---

# services.libeufin

## `services.libeufin.bank.enable`

Whether to enable libeufin core banking system and web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.package`

The libeufin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libeufin
```

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.createLocalDatabase`

Whether to enable automatic creation of a local postgres database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.debug`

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

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.initialAccounts`

Accounts to enable before the bank service starts.

This is mainly needed for the nexus currency conversion since the exchange's bank account is expected to be already registered.

Don't forget to change the account passwords afterwards.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.openFirewall`

Whether to open ports in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.settings`

Configuration options for the libeufin bank system config file.

For a list of all possible options, please see the man page [`libeufin-bank.conf(5)`](https://docs.taler.net/manpages/libeufin-bank.conf.5.html)

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.settings.libeufin-bank.CURRENCY`

The currency under which the libeufin-bank should operate.

This defaults to the GNU taler module's currency for convenience but if you run libeufin-bank separately from taler, you must set this yourself.

**Type:** `string`

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.settings.libeufin-bank.PORT`

The port on which libeufin-bank should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8082
```

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.settings.libeufin-bank.SUGGESTED_WITHDRAWAL_EXCHANGE`

Exchange that is suggested to wallets when withdrawing.

Note that, in order for withdrawals to work, your libeufin-bank must be able to communicate with and send money etc. to the bank at which the exchange used for withdrawals has its bank account.

If you also have your own bank and taler exchange network, you probably want to set one of your exchange's url here instead of the demo exchange.

This setting must always be set in order for the Android app to not crash during the withdrawal process but the exchange to be used can always be changed in the app.

**Type:** `string`

**Default:**

```nix
"https://exchange.demo.taler.net/"
```

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.bank.settings.libeufin-bankdb-postgres.CONFIG`

The database connection string for the libeufin-bank database.

**Type:** `string`

**Declared in:** [nixos/modules/services/finance/libeufin/bank.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/bank.nix)

## `services.libeufin.nexus.enable`

Whether to enable libeufin core banking system and web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.package`

The libeufin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libeufin
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.createLocalDatabase`

Whether to enable automatic creation of a local postgres database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.debug`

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

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.openFirewall`

Whether to open ports in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings`

Configuration options for the libeufin nexus config file.

For a list of all possible options, please see the man page [`libeufin-nexus.conf(5)`](https://docs.taler.net/manpages/libeufin-nexus.conf.5.html)

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.libeufin-nexusdb-postgres.CONFIG`

The database connection string for the libeufin-nexus database.

**Type:** `string`

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.BANK_DIALECT`

Name of the following combination: EBICS version and ISO20022 recommendations that Nexus would honor in the communication with the bank.

Currently only the "postfinance" or "gls" value is supported.

**Type:** `one of "postfinance", "gls"`

**Example:**

```nix
"postfinance"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.BANK_PUBLIC_KEYS_FILE`

Filesystem location where Nexus should store the bank public keys.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/libeufin-nexus/bank-ebics-keys.json"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.BIC`

BIC of the bank account that is associated with the EBICS subscriber.

**Type:** `non-empty string`

**Example:**

```nix
"POFICHBEXXX"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.CLIENT_PRIVATE_KEYS_FILE`

Filesystem location where Nexus should store the subscriber private keys.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/libeufin-nexus/client-ebics-keys.json"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.CURRENCY`

Name of the fiat currency.

**Type:** `non-empty string`

**Example:**

```nix
"CHF"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.HOST_BASE_URL`

URL of the EBICS server.

**Type:** `non-empty string`

**Example:**

```nix
"https://ebics.postfinance.ch/ebics/ebics.aspx"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.HOST_ID`

Name of the EBICS host.

**Type:** `non-empty string`

**Example:**

```nix
"PFEBICS"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.IBAN`

IBAN of the bank account that is associated with the EBICS subscriber.

**Type:** `non-empty string`

**Example:**

```nix
"CH7789144474425692816"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.NAME`

Legal entity that is associated with the EBICS subscriber.

**Type:** `non-empty string`

**Example:**

```nix
"John Smith S.A."
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.PARTNER_ID`

Partner ID of the EBICS subscriber.

This value must be assigned by the bank after having activated a new EBICS subscriber.

**Type:** `non-empty string`

**Example:**

```nix
"PFC00563"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-ebics.USER_ID`

User ID of the EBICS subscriber.

This value must be assigned by the bank after having activated a new EBICS subscriber.

**Type:** `non-empty string`

**Example:**

```nix
"PFC00563"
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.nexus.settings.nexus-httpd.PORT`

The port on which libeufin-bank should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8084
```

**Declared in:** [nixos/modules/services/finance/libeufin/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/nexus.nix)

## `services.libeufin.settings`

Global configuration options for the libeufin bank system config file.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/finance/libeufin/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/finance/libeufin/module.nix)
