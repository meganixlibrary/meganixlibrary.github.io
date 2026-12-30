---
title: "services.dufs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dufs"
license: "MIT"
options: 10
---

# services.dufs

## `services.dufs.enable`

Whether to enable dufs file server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.package`

The dufs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dufs
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.bindAddresses`

IP addresses on which dufs listens.

**Type:** `non-empty (list of string)`

**Default:**

```nix
[
  "127.0.0.1"
]
```

**Example:**

```nix
[
  "127.0.0.1"
  "::1"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html). Use `DUFS_AUTH` in this file to keep authentication credentials out of the world-readable Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/dufs.env"
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.group`

Group under which dufs runs.

**Type:** `string`

**Default:**

```nix
"dufs"
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.openFirewall`

Whether to enable opening the dufs TCP port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.port`

TCP port on which dufs listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.servePath`

Path served by dufs. The default path `/var/lib/dufs` is created automatically. Any other path must already exist and be accessible to the configured user and group.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/dufs"
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.settings`

Settings written to the dufs YAML configuration file. See the [dufs configuration documentation](https://github.com/sigoden/dufs#configuration-file) for available values. Configure `serve-path`, `bind`, and `port` with their dedicated NixOS options instead.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  allow-delete = true;
  allow-upload = true;
  compress = "low";
  hidden = [
    "*.tmp"
  ];
}
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)

## `services.dufs.user`

User account under which dufs runs.

**Type:** `string`

**Default:**

```nix
"dufs"
```

**Declared in:** [nixos/modules/services/network-filesystems/dufs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/dufs.nix)
