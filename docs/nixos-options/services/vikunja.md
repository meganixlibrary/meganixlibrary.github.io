---
title: "services.vikunja"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vikunja"
license: "MIT"
options: 13
---

# services.vikunja

## `services.vikunja.enable`

Whether to enable vikunja service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.package`

The vikunja package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vikunja
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.address`

The IP address to bind to.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.database.database`

Database name.

**Type:** `string`

**Default:**

```nix
"vikunja"
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.database.host`

Database host address. Can also be a socket.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.database.path`

Path to the sqlite3 database file.

**Type:** `string`

**Default:**

```nix
"/var/lib/vikunja/vikunja.db"
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.database.type`

Database engine to use.

**Type:** `one of "sqlite", "mysql", "postgres"`

**Default:**

```nix
"sqlite"
```

**Example:**

```nix
"postgres"
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"vikunja"
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.environmentFiles`

List of environment files set in the vikunja systemd service. For example passwords should be set in one of these files.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.frontendHostname`

The Hostname under which the frontend is running.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.frontendScheme`

Whether the site is available via http or https.

**Type:** `one of "http", "https"`

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.port`

The TCP port exposed by the API.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3456
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)

## `services.vikunja.settings`

Vikunja configuration. Refer to <https://vikunja.io/docs/config-options/> for details on supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/vikunja.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/vikunja.nix)
