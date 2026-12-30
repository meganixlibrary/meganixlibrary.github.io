---
title: "services.harmonia"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.harmonia"
license: "MIT"
options: 22
---

# services.harmonia

## `services.harmonia.package`

The harmonia package to use.

**Type:** `package`

**Default:**

```nix
pkgs.harmonia
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.cache.enable`

Whether to enable Harmonia: Nix binary cache written in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.cache.settings`

Settings to merge with the default configuration. For the list of the default configuration, see <https://github.com/nix-community/harmonia/tree/master#configuration>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.cache.signKeyPath`

DEPRECATED: Use `services.harmonia.cache.signKeyPaths` instead. Path to the signing key to use for signing the cache

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.cache.signKeyPaths`

Paths to the signing keys to use for signing the cache

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.daemon.enable`

Whether to enable Harmonia daemon: Nix daemon protocol implementation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.daemon.dbPath`

Path to the Nix database

**Type:** `string`

**Default:**

```nix
"/nix/var/nix/db/db.sqlite"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.daemon.logLevel`

Log level for the daemon

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.daemon.socketPath`

Path where the daemon socket will be created

**Type:** `string`

**Default:**

```nix
"/run/harmonia-daemon/socket"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.daemon.storeDir`

Path to the Nix store directory

**Type:** `string`

**Default:**

```nix
"/nix/store"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.enable`

Whether to enable harmonia-gc, a faster nix-collect-garbage.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.automatic`

Run garbage collection automatically on a schedule.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.chunkSize`

Number of dead paths invalidated per database transaction. Lower values keep the WAL (and its disk use) smaller during deletion at the cost of more checkpoints; null uses the built-in default.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.dates`

When to run garbage collection. Calendar event in the format specified by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `(optionally newline-terminated) single-line string or list of string`

**Default:**

```nix
[
  "03:15"
]
```

**Example:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.deleteOlderThan`

Delete profile generations older than this.

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Example:**

```nix
"30d"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.ensureFree`

Free space until this much is available, then stop. Accepts an absolute size like "50G" or a percentage of the store's filesystem like "20%".

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Example:**

```nix
"50G"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.extraArgs`

Extra arguments to pass to harmonia-gc.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.gcRootsDirs`

Extra directories to scan for GC roots, treated like the standard gcroots directory. Nix only scans its own state directories; this keeps roots that live elsewhere from being collected.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/mnt/extra-roots"
]
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.keepRecent`

Keep store paths registered within this time window. Avoids deleting build dependencies fetched during a recent build.

**Type:** `null or (optionally newline-terminated) single-line string`

**Default:**

```nix
null
```

**Example:**

```nix
"1d"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.noVacuum`

Skip the SQLite VACUUM after garbage collection. Enable on busy builders, where concurrent nix-daemon readers prevent cleanup of the database-sized WAL that VACUUM produces.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.persistent`

Run on next boot if a scheduled run was missed.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)

## `services.harmonia.gc.randomizedDelaySec`

Randomized delay before each run.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"0"
```

**Example:**

```nix
"45min"
```

**Declared in:** [nixos/modules/services/networking/harmonia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/harmonia.nix)
