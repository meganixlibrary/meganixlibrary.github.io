---
title: "image"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=image"
license: "MIT"
options: 28
---

# image

## `image.baseName`

Basename of the image filename without any extension (e.g. `image_1`).

**Type:** `string`

**Default:**

```nix
nixos-image-${config.system.nixos.label}-${pkgs.stdenv.hostPlatform.system}
```

**Declared in:** [nixos/modules/image/file-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/file-options.nix)

## `image.extension`

Extension of the image filename (e.g. `raw`).

**Type:** `string`

**Declared in:** [nixos/modules/image/file-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/file-options.nix)

## `image.fileName`

Filename of the image including all extensions (e.g `image_1.raw` or `image_1.raw.zst`).

**Type:** `string`

**Default:**

```nix
${config.image.baseName}.${config.image.extension}
```

**Declared in:** [nixos/modules/image/file-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/file-options.nix)

## `image.filePath`

Path of the image, relative to `$out` in `system.build.image`. While it defaults to `config.image.fileName`, it can be different for builders where the image is in sub directory, such as `iso`, `sd-card` or `kexec` images.

**Type:** `string`

**Default:**

```nix
config.image.fileName
```

**Declared in:** [nixos/modules/image/file-options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/file-options.nix)

## `image.modules`

image-specific NixOS Modules used for `system.build.images`.

**Type:** `attribute set of module`

**Declared in:** [nixos/modules/image/images.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/images.nix)

## `image.repart.enable`

Whether to enable systemd-repart boot image.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.package`

The systemd-repart package to use.

**Type:** `package`

**Default:**

```nix
pkgs.buildPackages.systemd
```

**Example:**

```nix
pkgs.buildPackages.systemdMinimal.override { withCryptsetup = true; }
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.compression.enable`

Whether to enable Image compression.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.compression.algorithm`

Compression algorithm

**Type:** `one of "zstd", "xz", "zstd-seekable"`

**Default:**

```nix
"zstd"
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.compression.level`

Compression level. The available range depends on the used algorithm.

**Type:** `signed integer`

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.imageSize`

Size of the produced image in bytes with optional K, M, G, T suffix, or 'auto' to determine the minimal size automatically

**Type:** `string matching the pattern ^([0-9]+[KMGTP]?|auto)$`

**Default:**

```nix
"auto"
```

**Example:**

```nix
"512G"
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.mkfsOptions`

Specify extra options for created file systems. The specified options are converted to individual environment variables of the format `SYSTEMD_REPART_MKFS_OPTIONS_<FSTYPE>`.

See [upstream systemd documentation](https://github.com/systemd/systemd/blob/v255/docs/ENVIRONMENT.md?plain=1#L575-L577) for information about the usage of these environment variables.

The example would produce the following environment variable:

```
SYSTEMD_REPART_MKFS_OPTIONS_VFAT="-S 512 -c"
```

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  vfat = [ "-S 512" "-c" ];
}
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.name`

Name of the image.

If this option is unset but config.system.image.id is set, config.system.image.id is used as the default value.

**Type:** `string`

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.partitions`

Specify partitions as a set of the names of the partitions with their configuration as the key.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "10-esp" = {
    contents = {
      "/EFI/BOOT/BOOTX64.EFI".source =
        "${config.systemd.package}/lib/systemd/boot/efi/systemd-bootx64.efi";
    };
    repartConfig = {
      Type = "esp";
      Format = "vfat";
    };
  };
  "20-root" = {
    storePaths = [ config.system.build.toplevel ];
    repartConfig = {
      Type = "root";
      Format = "ext4";
      Minimize = "guess";
    };
  };
};
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.partitions.<name>.contents`

The contents to end up in the filesystem image.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/EFI/BOOT/BOOTX64.EFI".source =
    "${config.systemd.package}/lib/systemd/boot/efi/systemd-bootx64.efi";

  "/loader/entries/nixos.conf".source = systemdBootEntry;
}
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.partitions.<name>.contents.<name>.source`

Path of the source file.

**Type:** `absolute path`

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.partitions.<name>.nixStorePrefix`

The prefix to use for store paths. Defaults to `/nix/store`. This is useful when you want to build a partition that only contains store paths and is mounted under `/nix/store` or if you want to create the store paths below a parent path (e.g., `/@nix/nix/store`).

**Type:** `absolute path`

**Default:**

```nix
"/nix/store"
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.partitions.<name>.repartConfig`

Specify the repart options for a partition as a structural setting. See [`repart.d(5)`](https://www.freedesktop.org/software/systemd/man/repart.d.html) for all available options.

**Type:** `attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SizeMaxBytes = "2G";
  SizeMinBytes = "512M";
  Type = "home";
}
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.partitions.<name>.storePaths`

The store paths to include in the partition.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.sectorSize`

The sector size of the disk image produced by systemd-repart. This value must be a power of 2 between 512 and 4096.

**Type:** `null or signed integer`

**Default:**

```nix
512
```

**Example:**

```nix
4096
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.seed`

A UUID to use as a seed. You can set this to `random` to explicitly randomize the partition UUIDs. See [`systemd-repart(8)`](https://www.freedesktop.org/software/systemd/man/systemd-repart.html) for more information.

**Type:** `null or string`

**Default:**

```nix
"0867da16-f251-457d-a9e8-c31f9a3c220b"
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.split`

Enables generation of split artifacts from partitions. If enabled, for each partition with SplitName= set, a separate output file containing just the contents of that partition is generated.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)

## `image.repart.verityStore.enable`

Whether to enable building images with a dm-verity protected nix store.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/image/repart-verity-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart-verity-store.nix)

## `image.repart.verityStore.partitionIds.esp`

Specify the attribute name of the ESP.

**Type:** `string`

**Default:**

```nix
"00-esp"
```

**Declared in:** [nixos/modules/image/repart-verity-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart-verity-store.nix)

## `image.repart.verityStore.partitionIds.store`

Specify the attribute name of the store partition.

**Type:** `string`

**Default:**

```nix
"20-store"
```

**Declared in:** [nixos/modules/image/repart-verity-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart-verity-store.nix)

## `image.repart.verityStore.partitionIds.store-verity`

Specify the attribute name of the store's dm-verity hash partition.

**Type:** `string`

**Default:**

```nix
"10-store-verity"
```

**Declared in:** [nixos/modules/image/repart-verity-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart-verity-store.nix)

## `image.repart.verityStore.ukiPath`

Specify the location on the ESP where the UKI is placed.

**Type:** `string`

**Default:**

```nix
"/EFI/Linux/\${config.system.boot.loader.ukiFile}"
```

**Declared in:** [nixos/modules/image/repart-verity-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart-verity-store.nix)

## `image.repart.version`

Version of the image

**Type:** `null or string`

**Default:**

```nix
config.system.image.version
```

**Declared in:** [nixos/modules/image/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/image/repart.nix)
