---
title: "services.rust-federation-tester"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rust-federation-tester"
license: "MIT"
options: 6
---

# services.rust-federation-tester

## `services.rust-federation-tester.enable`

Whether to enable rust-federation-tester.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/rust-federation-tester.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/rust-federation-tester.nix)

## `services.rust-federation-tester.settings`

Settings representing the values in `config.yaml` of the service.

Refer to [`config.yaml.example`](https://github.com/MTRNord/rust-federation-tester/blob/main/config.yaml.example) for supported values.

**Type:** `open submodule of (JSON value)`

**Declared in:** [nixos/modules/services/matrix/rust-federation-tester.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/rust-federation-tester.nix)

## `services.rust-federation-tester.settings.database_url`

The database to store accounts and statistics.

**Type:** `string`

**Default:**

```nix
"sqlite:///var/lib/rust-federation-tester/db?mode=rwc"
```

**Example:**

```nix
"postgres://localhost/db?currentSchema=schema"
```

**Declared in:** [nixos/modules/services/matrix/rust-federation-tester.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/rust-federation-tester.nix)

## `services.rust-federation-tester.settings.frontend_url`

URL of the service's frontend.

**Type:** `string`

**Example:**

```nix
"federation-tester.example.org"
```

**Declared in:** [nixos/modules/services/matrix/rust-federation-tester.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/rust-federation-tester.nix)

## `services.rust-federation-tester.settings.listen_addr`

Address the API server should listen on.

**Type:** `string`

**Default:**

```nix
"[::]:8080"
```

**Example:**

```nix
"unix:/run/rust-federation-tester/rust-federation-tester.sock"
```

**Declared in:** [nixos/modules/services/matrix/rust-federation-tester.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/rust-federation-tester.nix)

## `services.rust-federation-tester.settings.smtp.enabled`

Whether to enable mail delivery for configured alerts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/rust-federation-tester.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/rust-federation-tester.nix)
