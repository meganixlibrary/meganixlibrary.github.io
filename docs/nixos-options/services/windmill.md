---
title: "services.windmill"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.windmill"
license: "MIT"
options: 11
---

# services.windmill

## `services.windmill.enable`

Whether to enable windmill service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.package`

The windmill package to use.

**Type:** `package`

**Default:**

```nix
pkgs.windmill
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.baseUrl`

The base url that windmill will be served on.

**Type:** `string`

**Default:**

```nix
"https://localhost:\$\{toString config.services.windmill.serverPort}";
```

**Example:**

```nix
"https://windmill.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.database.createLocally`

Whether to create a local database automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"windmill"
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.database.url`

Database url. Note that any secret here would be world-readable. Use `services.windmill.database.urlPath` unstead to include secrets in the url.

**Type:** `string`

**Default:**

```nix
"postgres://\$\{config.services.windmill.database.name}?host=/var/run/postgresql";
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.database.urlPath`

Path to the file containing the database url windmill should connect to. This is not deducted from database user and name as it might contain a secret

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"config.age.secrets.DATABASE_URL_FILE.path"
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"windmill"
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.logLevel`

Log level

**Type:** `one of "error", "warn", "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.lspPort`

Port the windmill lsp listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3001
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)

## `services.windmill.serverPort`

Port the windmill server listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8001
```

**Declared in:** [nixos/modules/services/web-apps/windmill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/windmill.nix)
