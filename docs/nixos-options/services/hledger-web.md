---
title: "services.hledger-web"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hledger-web"
license: "MIT"
options: 9
---

# services.hledger-web

## `services.hledger-web.enable`

Whether to enable hledger-web service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)

## `services.hledger-web.allow`

User's access level for changing data.

- view: view only permission.
- add: view and add permissions.
- edit: view, add, and edit permissions.
- sandstorm: permissions from the `X-Sandstorm-Permissions` request header.

**Type:** `one of "view", "add", "edit", "sandstorm"`

**Default:**

```nix
"view"
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)

## `services.hledger-web.baseUrl`

Base URL, when sharing over a network.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://example.org"
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)

## `services.hledger-web.extraOptions`

Extra command line arguments to pass to hledger-web.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--forecast"
]
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)

## `services.hledger-web.host`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)

## `services.hledger-web.journalFiles`

Paths to journal files relative to [`services.hledger-web.stateDir`](#serviceshledger-webstatedir).

**Type:** `list of string`

**Default:**

```nix
[
  ".hledger.journal"
]
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)

## `services.hledger-web.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Example:**

```nix
80
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)

## `services.hledger-web.serveApi`

Whether to enable serving only the JSON web API, without the web UI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)

## `services.hledger-web.stateDir`

Path the service has access to. If left as the default value this directory will automatically be created before the hledger-web server starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/hledger-web"
```

**Declared in:** [nixos/modules/services/web-apps/hledger-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hledger-web.nix)
