---
title: "services.cadvisor"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cadvisor"
license: "MIT"
options: 11
---

# services.cadvisor

## `services.cadvisor.enable`

Whether to enable Cadvisor service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.extraOptions`

Additional cadvisor options.

See <https://github.com/google/cadvisor/blob/master/docs/runtime_options.md> for available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.listenAddress`

Cadvisor listening host

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.port`

Cadvisor listening port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.storageDriver`

Cadvisor storage driver.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"influxdb"
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.storageDriverDb`

Cadvisord storage driver database name.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.storageDriverHost`

Cadvisor storage driver host.

**Type:** `string`

**Default:**

```nix
"localhost:8086"
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.storageDriverPassword`

Cadvisor storage driver password.

Warning: this password is stored in the world-readable Nix store. It's recommended to use the `storageDriverPasswordFile` option since that gives you control over the security of the password. `storageDriverPasswordFile` also takes precedence over `storageDriverPassword`.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.storageDriverPasswordFile`

File that contains the cadvisor storage driver password.

`storageDriverPasswordFile` takes precedence over `storageDriverPassword`

Warning: when `storageDriverPassword` is non-empty this defaults to a file in the world-readable Nix store that contains the value of `storageDriverPassword`.

It's recommended to override this with a path not in the Nix store. Tip: use [nixops key management](https://nixos.org/nixops/manual/#idm140737318306400)

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.storageDriverSecure`

Cadvisor storage driver, enable secure communication.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)

## `services.cadvisor.storageDriverUser`

Cadvisor storage driver username.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/monitoring/cadvisor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cadvisor.nix)
