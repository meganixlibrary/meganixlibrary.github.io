---
title: "services.yandex-disk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.yandex-disk"
license: "MIT"
options: 6
---

# services.yandex-disk

## `services.yandex-disk.enable`

Whether to enable Yandex-disk client. See <https://disk.yandex.ru/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/yandex-disk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/yandex-disk.nix)

## `services.yandex-disk.directory`

The directory to use for Yandex.Disk storage

**Type:** `absolute path`

**Default:**

```nix
"/home/Yandex.Disk"
```

**Declared in:** [nixos/modules/services/network-filesystems/yandex-disk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/yandex-disk.nix)

## `services.yandex-disk.excludes`

Comma-separated list of directories which are excluded from synchronization.

**Type:** `strings concatenated with ","`

**Default:**

```nix
""
```

**Example:**

```nix
"data,backup"
```

**Declared in:** [nixos/modules/services/network-filesystems/yandex-disk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/yandex-disk.nix)

## `services.yandex-disk.password`

Your yandex.com password. Warning: it will be world-readable in /nix/store.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/yandex-disk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/yandex-disk.nix)

## `services.yandex-disk.user`

The user the yandex-disk daemon should run as.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/network-filesystems/yandex-disk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/yandex-disk.nix)

## `services.yandex-disk.username`

Your yandex.com login name.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/yandex-disk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/yandex-disk.nix)
