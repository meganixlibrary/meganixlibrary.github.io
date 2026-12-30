---
title: "boot.zswap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.zswap"
license: "MIT"
options: 6
---

# boot.zswap

## `boot.zswap.enable`

Whether to enable Zswap (Compressed Cache for Swap Pages).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/zswap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zswap.nix)

## `boot.zswap.acceptThresholdPercent`

Threshold percentage at which zswap starts accepting pages again after the pool becomes full (1-100).

This parameter provides hysteresis to prevent pool oscillation. When the pool usage drops below this threshold, zswap starts accepting new pages. Default is 90% as recommended by kernel documentation.

**Type:** `integer between 1 and 100 (both inclusive)`

**Default:**

```nix
90
```

**Declared in:** [nixos/modules/system/boot/zswap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zswap.nix)

## `boot.zswap.compressor`

Compression algorithm to use for zswap.

Available options:

- 'zstd': Best compression ratio, excellent for Nix builds (default)
- 'lz4': Fastest compression, lowest latency
- 'lz4hc': High-compression variant of lz4, slower but better ratio
- 'lzo': Good balance of speed and compression (kernel default)
- 'deflate': Higher compression, slower processing
- '842': Hardware-accelerated compression on supported systems

Note: The chosen algorithm must be supported by your kernel configuration.

**Type:** `one of "zstd", "lz4", "lzo", "lz4hc", "deflate", "842"`

**Default:**

```nix
"zstd"
```

**Declared in:** [nixos/modules/system/boot/zswap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zswap.nix)

## `boot.zswap.maxPoolPercent`

The maximum percentage of system memory that Zswap can occupy (1-100).

Higher values provide more compression cache but increase memory pressure. Default is 25% (higher than kernel default of 20%) for better Nix build performance.

Recommended ranges:

- Desktop systems: 15-25%
- Low-memory systems: 30-50%
- Server systems: 10-20%

**Type:** `integer between 1 and 100 (both inclusive)`

**Default:**

```nix
25
```

**Declared in:** [nixos/modules/system/boot/zswap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zswap.nix)

## `boot.zswap.shrinkerEnabled`

Enable the zswap shrinker to reclaim memory when under pressure.

When enabled, the shrinker will automatically reclaim compressed pages from the zswap pool when the system is under memory pressure, helping to prevent out-of-memory situations.

It is recommended to keep this enabled for most workloads, especially on systems with limited memory.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/zswap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zswap.nix)

## `boot.zswap.zpool`

Kernel zpool allocator. 'zsmalloc' is strongly recommended for kernels >= 6.3 as it offers the best density. For older kernels, 'zbud' is the fallback.

Note: 'zbud' and 'z3fold' were removed from Linux kernel 6.15 and later.

**Type:** `one of "zsmalloc", "zbud", "z3fold"`

**Default:**

```nix
if kernel >= 6.3 then "zsmalloc" else "zbud"
```

**Declared in:** [nixos/modules/system/boot/zswap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zswap.nix)
