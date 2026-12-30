---
title: "services.rustfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rustfs"
license: "MIT"
options: 7
---

# services.rustfs

## `services.rustfs.enable`

Whether to enable RustFS Object Storage Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/rustfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/rustfs.nix)

## `services.rustfs.package`

The rustfs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rustfs
```

**Declared in:** [nixos/modules/services/web-servers/rustfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/rustfs.nix)

## `services.rustfs.environmentFile`

Path to environment file containing secrets like RUSTFS_ACCESS_KEY or RUSTFS_SECRET_KEY.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-servers/rustfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/rustfs.nix)

## `services.rustfs.group`

The group RustFS should run as.

**Type:** `string`

**Default:**

```nix
"rustfs"
```

**Declared in:** [nixos/modules/services/web-servers/rustfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/rustfs.nix)

## `services.rustfs.settings`

Options for RustFS configuration. Refer to <https://docs.rustfs.com/installation/linux/single-node-single-disk.html#_5-configure-environment-variables> for details on supported values.

**Type:** `open submodule of attribute set of (string or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RUSTFS_CONSOLE_ENABLE = "true";
  RUSTFS_VOLUMES = "/mnt/rustfs";
}
```

**Declared in:** [nixos/modules/services/web-servers/rustfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/rustfs.nix)

## `services.rustfs.settings.RUSTFS_VOLUMES`

The directory where RustFS stores it's data.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/rustfs"
```

**Declared in:** [nixos/modules/services/web-servers/rustfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/rustfs.nix)

## `services.rustfs.user`

The user RustFS should run as.

**Type:** `string`

**Default:**

```nix
"rustfs"
```

**Declared in:** [nixos/modules/services/web-servers/rustfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/rustfs.nix)
