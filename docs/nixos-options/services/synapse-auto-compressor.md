---
title: "services.synapse-auto-compressor"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.synapse-auto-compressor"
license: "MIT"
options: 7
---

# services.synapse-auto-compressor

## `services.synapse-auto-compressor.enable`

Whether to enable synapse-auto-compressor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/synapse-auto-compressor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/synapse-auto-compressor.nix)

## `services.synapse-auto-compressor.package`

The rust-synapse-compress-state package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rust-synapse-compress-state
```

**Declared in:** [nixos/modules/services/matrix/synapse-auto-compressor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/synapse-auto-compressor.nix)

## `services.synapse-auto-compressor.postgresUrl`

Connection string to postgresql in the [rust `postgres` crate config format](https://docs.rs/postgres/latest/postgres/config/struct.Config.html). The module will attempt to build a URL-style connection string out of the `services.matrix-synapse.settings.database.args` if a local synapse is enabled.

**Type:** `string`

**Default:**

```nix
let
  synapseConfig = config.services.matrix-synapse;
  args = synapseConfig.settings.database.args;
in
if synapseConfig.enable then
  ''postgresql://${args.user}${lib.optionalString (args ? password) (":" + args.password)}@${
    lib.escapeURL (if (args ? host) then args.host else "/run/postgresql")
  }${lib.optionalString (args ? port) (":" + args.port)}${args.database}''
else
  null;
```

**Example:**

```nix
"postgresql://username:password@mydomain.com:port/database"
```

**Declared in:** [nixos/modules/services/matrix/synapse-auto-compressor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/synapse-auto-compressor.nix)

## `services.synapse-auto-compressor.settings.chunk_size`

The number of state groups to work on at once. All of the entries from `state_groups_state` are requested from the database for state groups that are worked on. Therefore small chunk sizes may be needed on machines with low memory.

Note: if the compressor fails to find space savings on the chunk as a whole (which may well happen in rooms with lots of backfill in) then the entire chunk is skipped.

**Type:** `signed integer`

**Default:**

```nix
500
```

**Declared in:** [nixos/modules/services/matrix/synapse-auto-compressor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/synapse-auto-compressor.nix)

## `services.synapse-auto-compressor.settings.chunks_to_compress`

`chunks_to_compress` chunks of size `chunk_size` will be compressed. The higher this number is set to, the longer the compressor will run for.

**Type:** `signed integer`

**Default:**

```nix
100
```

**Declared in:** [nixos/modules/services/matrix/synapse-auto-compressor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/synapse-auto-compressor.nix)

## `services.synapse-auto-compressor.settings.levels`

Sizes of each new level in the compression algorithm, as a comma-separated list. The first entry in the list is for the lowest, most granular level, with each subsequent entry being for the next highest level. The number of entries in the list determines the number of levels that will be used. The sum of the sizes of the levels affects the performance of fetching the state from the database, as the sum of the sizes is the upper bound on the number of iterations needed to fetch a given set of state.

**Type:** `list of signed integer`

**Default:**

```nix
[
  100
  50
  25
]
```

**Declared in:** [nixos/modules/services/matrix/synapse-auto-compressor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/synapse-auto-compressor.nix)

## `services.synapse-auto-compressor.startAt`

How often to run this service in systemd calendar syntax (see [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html))

**Type:** `string or list of string`

**Default:**

```nix
"weekly"
```

**Example:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/matrix/synapse-auto-compressor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/synapse-auto-compressor.nix)
