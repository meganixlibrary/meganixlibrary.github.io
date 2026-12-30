---
title: "services.alerta"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.alerta"
license: "MIT"
options: 10
---

# services.alerta

## `services.alerta.enable`

Whether to enable alerta.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.authenticationRequired`

Whether users must authenticate when using the web UI or command-line tool

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.bind`

Address to bind to. The default is to bind to all addresses

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.corsOrigins`

List of URLs that can access the API for Cross-Origin Resource Sharing (CORS)

**Type:** `list of string`

**Default:**

```nix
[
  "http://localhost"
  "http://localhost:5000"
]
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.databaseName`

Name of the database instance to connect to

**Type:** `string`

**Default:**

```nix
"monitoring"
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.databaseUrl`

URL of the MongoDB or PostgreSQL database to connect to

**Type:** `string`

**Default:**

```nix
"mongodb://localhost"
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.extraConfig`

These lines go into alertad.conf verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.logDir`

Location where the logfiles are stored

**Type:** `absolute path`

**Default:**

```nix
"/var/log/alerta"
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.port`

Port of Alerta

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)

## `services.alerta.signupEnabled`

Whether to prevent sign-up of new users via the web UI

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/alerta.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alerta.nix)
