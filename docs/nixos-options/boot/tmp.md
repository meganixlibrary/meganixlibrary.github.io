---
title: "boot.tmp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.tmp"
license: "MIT"
options: 9
---

# boot.tmp

## `boot.tmp.cleanOnBoot`

Whether to delete all files in `/tmp` during boot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/tmp.nix)

## `boot.tmp.tmpfsHugeMemoryPages`

- `never` - Do not allocate huge memory pages. This is the default.
- `always` - Attempt to allocate huge memory page every time a new page is needed.
- `within_size` - Only allocate huge memory pages if it will be fully within i_size. Also respect madvise(2) hints. Recommended.
- `advise` - Only allocate huge memory pages if requested with madvise(2).

**Type:** `one of "never", "always", "within_size", "advise"`

**Default:**

```nix
"never"
```

**Example:**

```nix
"within_size"
```

**Declared in:** [nixos/modules/system/boot/tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/tmp.nix)

## `boot.tmp.tmpfsSize`

Size of tmpfs in percentage. Percentage is defined by systemd.

**Type:** `string or (positive integer, meaning >0)`

**Default:**

```nix
"50%"
```

**Declared in:** [nixos/modules/system/boot/tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/tmp.nix)

## `boot.tmp.useTmpfs`

Whether to mount a tmpfs on `/tmp` during boot.

> **Note:** Large Nix builds can fail if the mounted tmpfs is not large enough. In such a case either increase the tmpfsSize or disable this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/tmp.nix)

## `boot.tmp.useZram`

Whether to mount a zram device on `/tmp` during boot.

> **Note:** Large Nix builds can fail if the mounted zram device is not large enough. In such a case either increase the zramSettings.zram-size or disable this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/zram-as-tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zram-as-tmp.nix)

## `boot.tmp.zramSettings.compression-algorithm`

The compression algorithm to use for the zram device.

See: <https://github.com/systemd/zram-generator/blob/main/zram-generator.conf.example>

**Type:** `string`

**Default:**

```nix
"zstd"
```

**Example:**

```nix
"lzo-rle"
```

**Declared in:** [nixos/modules/system/boot/zram-as-tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zram-as-tmp.nix)

## `boot.tmp.zramSettings.fs-type`

The file system to put on the device.

See: <https://github.com/systemd/zram-generator/blob/main/zram-generator.conf.example>

**Type:** `string`

**Default:**

```nix
"ext4"
```

**Example:**

```nix
"ext2"
```

**Declared in:** [nixos/modules/system/boot/zram-as-tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zram-as-tmp.nix)

## `boot.tmp.zramSettings.options`

By default, file systems and swap areas are trimmed on-the-go by setting "discard". Setting this to the empty string clears the option.

See: <https://github.com/systemd/zram-generator/blob/main/zram-generator.conf.example>

**Type:** `string`

**Default:**

```nix
"X-mount.mode=1777,discard"
```

**Declared in:** [nixos/modules/system/boot/zram-as-tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zram-as-tmp.nix)

## `boot.tmp.zramSettings.zram-size`

The size of the zram device, as a function of MemTotal, both in MB. For example, if the machine has 1 GiB, and zram-size=ram/4, then the zram device will have 256 MiB. Fractions in the range 0.1–0.5 are recommended

See: <https://github.com/systemd/zram-generator/blob/main/zram-generator.conf.example>

**Type:** `string`

**Default:**

```nix
"ram * 0.5"
```

**Example:**

```nix
"min(ram / 2, 4096)"
```

**Declared in:** [nixos/modules/system/boot/zram-as-tmp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/zram-as-tmp.nix)
