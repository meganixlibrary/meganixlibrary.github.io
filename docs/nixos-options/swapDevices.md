---
title: "swapDevices"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=swapDevices"
license: "MIT"
options: 18
---

# swapDevices

## `swapDevices`

The swap devices and swap files. These must have been initialised using `mkswap`. Each element should be an attribute set specifying either the path of the swap device or file (`device`) or the label of the swap device (`label`, see `mkswap -L`). Using a label is recommended.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    device = "/dev/hda7";
  }
  {
    device = "/var/swapfile";
  }
  {
    label = "bigswap";
  }
]
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix), [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.device`

Path of the device or swap file.

**Type:** `non-empty string`

**Example:**

```nix
"/dev/sda3"
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.discardPolicy`

Specify the discard policy for the swap device. If "once", then the whole swap space is discarded at swapon invocation. If "pages", asynchronous discard on freed pages is performed, before returning to the available pages pool. With "both", both policies are activated. See `swapon(8)` for more information.

**Type:** `null or one of "once", "pages", "both"`

**Default:**

```nix
null
```

**Example:**

```nix
"once"
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.encrypted.enable`

The block device is backed by an encrypted one, adds this device as a initrd luks entry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix)

## `swapDevices.*.encrypted.blkDev`

Location of the backing encrypted device.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/dev/sda1"
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix)

## `swapDevices.*.encrypted.keyFile`

Path to a keyfile used to unlock the backing encrypted device. When systemd stage 1 is not enabled, at the time this keyfile is accessed, the `neededForBoot` filesystems (see `utils.fsNeededForBoot`) will have been mounted under `/mnt-root`, so the keyfile path should usually start with "/mnt-root/". When systemd stage 1 is enabled, `fsNeededForBoot` file systems will be mounted as needed under `/sysroot`, and the keyfile will not be accessed until its requisite mounts are done.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/mnt-root/root/.swapkey"
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix)

## `swapDevices.*.encrypted.label`

Label of the unlocked encrypted device. Set `fileSystems.<name?>.device` to `/dev/mapper/<label>` to mount the unlocked device.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"rootfs"
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix)

## `swapDevices.*.label`

Label of the device. Can be used instead of `device`.

**Type:** `string`

**Example:**

```nix
"swap"
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.options`

Options used to mount the swap.

**Type:** `list of non-empty string`

**Default:**

```nix
[
  "defaults"
]
```

**Example:**

```nix
[
  "nofail"
]
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.priority`

Specify the priority of the swap device. Priority is a value between 0 and 32767. Higher numbers indicate higher priority. null lets the kernel choose a priority, which will show up as a negative value.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
2048
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.randomEncryption`

Encrypt swap device with a random key. This way you won't have a persistent swap device.

HINT: run "cryptsetup benchmark" to test cipher performance on your machine.

WARNING: Don't try to hibernate when you have at least one swap partition with this option enabled! We have no way to set the partition into which hibernation image is saved, so if your image ends up on an encrypted one you would lose it!

WARNING #2: Do not use /dev/disk/by-uuid/… or /dev/disk/by-label/… as your swap device when using randomEncryption as the UUIDs and labels will get erased on every boot when the partition is encrypted. Best to use /dev/disk/by-partuuid/…

**Type:** `(submodule) or boolean convertible to it`

**Default:**

```nix
false
```

**Example:**

```nix
{
  cipher = "serpent-xts-plain64";
  enable = true;
  source = "/dev/random";
}
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.randomEncryption.enable`

Encrypt swap device with a random key. This way you won't have a persistent swap device.

WARNING: Don't try to hibernate when you have at least one swap partition with this option enabled! We have no way to set the partition into which hibernation image is saved, so if your image ends up on an encrypted one you would lose it!

WARNING #2: Do not use /dev/disk/by-uuid/… or /dev/disk/by-label/… as your swap device when using randomEncryption as the UUIDs and labels will get erased on every boot when the partition is encrypted. Best to use /dev/disk/by-partuuid/…

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.randomEncryption.allowDiscards`

Whether to allow TRIM requests to the underlying device. This option has security implications; please read the LUKS documentation before activating it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.randomEncryption.cipher`

Use specified cipher for randomEncryption.

Hint: Run "cryptsetup benchmark" to see which one is fastest on your machine.

**Type:** `string`

**Default:**

```nix
"aes-xts-plain64"
```

**Example:**

```nix
"serpent-xts-plain64"
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.randomEncryption.keySize`

Set the encryption key size for the plain device.

If not specified, the amount of data to read from `source` will be determined by cryptsetup.

See `cryptsetup-open(8)` for details.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
"512"
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.randomEncryption.sectorSize`

Set the sector size for the plain encrypted device type.

If not specified, the default sector size is determined from the underlying block device.

See `cryptsetup-open(8)` for details.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
"4096"
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.randomEncryption.source`

Define the source of randomness to obtain a random key for encryption.

**Type:** `string`

**Default:**

```nix
"/dev/urandom"
```

**Example:**

```nix
"/dev/random"
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)

## `swapDevices.*.size`

If this option is set, ‘device’ is interpreted as the path of a swapfile that will be created automatically with the indicated size in MiB (1024×1024 bytes).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
2048
```

**Declared in:** [nixos/modules/config/swap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/swap.nix)
