---
title: "services.btrbk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.btrbk"
license: "MIT"
options: 12
---

# services.btrbk

## `services.btrbk.extraPackages`

Extra packages for btrbk, like compression utilities for `stream_compress`.

**Note**: This option will get deprecated in future releases. Required compression programs will get automatically provided to btrbk depending on configured compression method in `services.btrbk.instances.<name>.settings` option.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.xz ]
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.instances`

Set of btrbk instances. The instance named `btrbk` is the default one.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.instances.<name>.onCalendar`

How often this btrbk instance is started. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format. Setting it to null disables the timer, thus this instance can only be started manually.

**Type:** `null or string`

**Default:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.instances.<name>.settings`

configuration options for btrbk. Nested attrsets translate to subsections.

**Type:** `open submodule of attribute set of (string or instances of this type recursively)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  snapshot_preserve = "14d";
  snapshot_preserve_min = "2d";
  volume = {
    "/mnt/btr_pool" = {
      subvolume = {
        home = {
          snapshot_create = "always";
        };
        rootfs = { };
      };
      target = "/mnt/btr_backup/mylaptop";
    };
  };
}
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.instances.<name>.settings.stream_compress`

Compress the btrfs send stream before transferring it from/to remote locations using a compression command.

**Type:** `one of "gzip", "pigz", "bzip2", "pbzip2", "bzip3", "xz", "lzo", "lz4", "zstd", "no"`

**Default:**

```nix
"no"
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.instances.<name>.snapshotOnly`

Whether to run in snapshot only mode. This skips backup creation and deletion steps. Useful when you want to manually backup to an external drive that might not always be connected. Use `btrbk -c /path/to/conf resume` to trigger manual backups. More examples [here](https://github.com/digint/btrbk#example-backups-to-usb-disk). See also `snapshot` subcommand in [`btrbk(1)`](https://digint.ch/btrbk/doc/btrbk.1.html).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.ioSchedulingClass`

IO scheduling class for btrbk (see `ionice(1)` for a quick description). Applies to local instances, and remote ones connecting by ssh if set to idle.

**Type:** `one of "idle", "best-effort", "realtime"`

**Default:**

```nix
"best-effort"
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.niceness`

Niceness for local instances of btrbk. Also applies to remote ones connecting via ssh when positive.

**Type:** `integer between -20 and 19 (both inclusive)`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.sshAccess`

SSH keys that should be able to make or push snapshots on this system remotely with btrbk

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.sshAccess.*.extraArgs`

Additional arguments to pass to ssh_filter_btrbk

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--log"
  "--restrict-path <path>"
]
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.sshAccess.*.key`

SSH public key allowed to login as user `btrbk` to run remote backups.

**Type:** `string`

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)

## `services.btrbk.sshAccess.*.roles`

What actions can be performed with this SSH key. See ssh_filter_btrbk(1) for details

**Type:** `list of (one of "info", "source", "target", "delete", "snapshot", "send", "receive")`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "source"
  "info"
  "send"
]
```

**Declared in:** [nixos/modules/services/backup/btrbk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/btrbk.nix)
