---
title: "services.blockbook-frontend"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.blockbook-frontend"
license: "MIT"
options: 23
---

# services.blockbook-frontend

## `services.blockbook-frontend`

Specification of one or more blockbook-frontend instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.enable`

Whether to enable blockbook-frontend application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.package`

The blockbook package to use.

**Type:** `package`

**Default:**

```nix
pkgs.blockbook
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.certFile`

To enable SSL, specify path to the name of certificate files without extension. Expecting `certFile.crt` and `certFile.key`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/secrets/blockbook-frontend-‹name›/certFile"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.coinName`

See <https://github.com/trezor/blockbook/blob/master/bchain/coins/blockchain.go#L61> for current of coins supported in master (Note: may differ from release).

**Type:** `string`

**Default:**

```nix
"Bitcoin"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.configFile`

Location of the blockbook configuration file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/blockbook-frontend-‹name›/config.json"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.cssDir`

Location of the dir with `main.css` CSS file. By default, the one shipped with the package is used.

**Type:** `absolute path`

**Default:**

```nix
"${package}/share/css/"
```

**Example:**

```nix
"${dataDir}/static/css/"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.dataDir`

Location of blockbook-frontend-‹name› data directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/blockbook-frontend-‹name›"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.debug`

Debug mode, return more verbose errors, reload templates on each request.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.extraCmdLineOptions`

Extra command line options to pass to Blockbook. Run blockbook --help to list all available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-workers=1"
  "-dbcache=0"
  "-logtosderr"
]
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.extraConfig`

Additional configurations to be appended to `coin.conf`. Overrides any already defined configuration options. See <https://github.com/trezor/blockbook/tree/master/configs/coins> for current configuration options supported in master (Note: may differ from release).

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
         "alternative_estimate_fee" = "whatthefee-disabled";
         "alternative_estimate_fee_params" = "{\"url\": \"https://whatthefee.io/data.json\", \"periodSeconds\": 60}";
         "fiat_rates" = "coingecko";
         "fiat_rates_params" = "{\"url\": \"https://api.coingecko.com/api/v3\", \"coin\": \"bitcoin\", \"periodSeconds\": 60}";
         "coin_shortcut" = "BTC";
         "coin_label" = "Bitcoin";
         "parse" = true;
         "subversion" = "";
         "address_format" = "";
         "xpub_magic" = 76067358;
         "xpub_magic_segwit_p2sh" = 77429938;
         "xpub_magic_segwit_native" = 78792518;
         "mempool_workers" = 8;
         "mempool_sub_workers" = 2;
         "block_addresses_to_keep" = 300;
       }
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.group`

The group as which to run blockbook-frontend-‹name›.

**Type:** `string`

**Default:**

```nix
"blockbook-frontend-‹name›"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.internal`

Internal http server binding `[address]:port`.

**Type:** `null or string`

**Default:**

```nix
":9030"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.messageQueueBinding`

Message Queue Binding `address:port`.

**Type:** `string`

**Default:**

```nix
"tcp://127.0.0.1:38330"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.public`

Public http server binding `[address]:port`.

**Type:** `null or string`

**Default:**

```nix
":9130"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.rpc.password`

RPC password for JSON-RPC connections. Warning: this is stored in cleartext in the Nix store!!! Use `configFile` or `passwordFile` if needed.

**Type:** `string`

**Default:**

```nix
"rpc"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.rpc.passwordFile`

File containing password of the RPC user. Note: This options is ignored when `configFile` is used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.rpc.port`

Port for JSON-RPC connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8030
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.rpc.url`

URL for JSON-RPC connections.

**Type:** `string`

**Default:**

```nix
"http://127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.rpc.user`

Username for JSON-RPC connections.

**Type:** `string`

**Default:**

```nix
"rpc"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.sync`

Synchronizes until tip, if together with zeromq, keeps index synchronized.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.templateDir`

Location of the HTML templates. By default, ones shipped with the package are used.

**Type:** `absolute path`

**Default:**

```nix
"${package}/share/templates/"
```

**Example:**

```nix
"${dataDir}/templates/static/"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)

## `services.blockbook-frontend.<name>.user`

The user as which to run blockbook-frontend-‹name›.

**Type:** `string`

**Default:**

```nix
"blockbook-frontend-‹name›"
```

**Declared in:** [nixos/modules/services/networking/blockbook-frontend.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/blockbook-frontend.nix)
