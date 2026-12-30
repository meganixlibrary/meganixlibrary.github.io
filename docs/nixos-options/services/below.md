---
title: "services.below"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.below"
license: "MIT"
options: 10
---

# services.below

## `services.below.enable`

Whether to enable 'below' resource monitor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.cgroupFilterOut`

A regexp matching the full paths of cgroups whose data shouldn't be collected

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"user.slice.*"
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.collect.diskStats`

Whether to enable dist_stat collection.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.collect.exitStats`

Whether to enable eBPF-based exitstats.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.collect.ioStats`

Whether to enable io.stat collection for cgroups.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.compression.enable`

Whether to enable data compression.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.dirs.log`

Where to store below's logs

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.dirs.store`

Where to store below's data

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/below"
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.retention.size`

Size limit for below's data, in bytes. Data is deleted oldest-first, in 24h 'shards'.

> **Note:** The size limit may be exceeded by at most the size of the active shard, as:
>
> - the active shard cannot be deleted;
> - the size limit is only enforced when a new shard is created.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)

## `services.below.retention.time`

Retention time, in seconds.

> **Note:** As data is stored in 24 hour shards which are discarded as a whole, only data expired by 24h (or more) is guaranteed to be discarded.

> **Note:** If `retention.size` is set, data may be discarded earlier than the specified time.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/below.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/below.nix)
