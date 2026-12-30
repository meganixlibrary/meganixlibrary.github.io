---
title: "services.tarsnap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tarsnap"
license: "MIT"
options: 22
---

# services.tarsnap

## `services.tarsnap.enable`

Whether to enable periodic tarsnap backups.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.package`

The tarsnap package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tarsnap
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives`

Tarsnap archive configurations. Each attribute names an archive to be created at a given time interval, according to the options associated with it. When uploading to the tarsnap server, archive names are suffixed by a 1 second resolution timestamp, with the format `%Y%m%d%H%M%S`.

For each member of the set is created a timer which triggers the instanced `tarsnap-archive-name` service unit. You may use `systemctl start tarsnap-archive-name` to manually trigger creation of `archive-name` at any time.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nixos =
    { directories = [ "/home" "/root/ssl" ];
    };

  gamedata =
    { directories = [ "/var/lib/minecraft" ];
      period      = "*:30";
    };
}
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.aggressiveNetworking`

Upload data over multiple TCP connections, potentially increasing tarsnap's bandwidth utilisation at the cost of slowing down all other network traffic. Not recommended unless TCP congestion is the dominant limiting factor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.cachedir`

The cache allows tarsnap to identify previously stored data blocks, reducing archival time and bandwidth usage.

Should the cache become desynchronized or corrupted, tarsnap will refuse to run until you manually rebuild the cache with `tarsnap --fsck`.

Set to `null` to disable caching.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/cache/tarsnap/${utils.escapeSystemdPath config.services.tarsnap.archives.<name>.keyfile}"
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.checkpointBytes`

Create a checkpoint every `checkpointBytes` of uploaded data (optionally specified using an SI prefix).

1GB is the minimum value. A higher value is recommended, as checkpointing is expensive.

Set to `null` to disable checkpointing.

**Type:** `null or string`

**Default:**

```nix
"1GB"
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.directories`

List of filesystem paths to archive.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.excludes`

Exclude files and directories matching these patterns.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.explicitSymlinks`

Whether to follow symlinks specified as archives.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.followSymlinks`

Whether to follow all symlinks in archive trees.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.includes`

Include only files and directories matching these patterns (the empty list includes everything).

Exclusions have precedence over inclusions.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.keyfile`

Set a specific keyfile for this archive. This defaults to `"/root/tarsnap.key"` if left unspecified.

Use this option if you want to run multiple backups concurrently - each archive must have a unique key. You can generate a write-only key derived from your master key (which is recommended) using `tarsnap-keymgmt(1)`.

Note: every archive must have an individual master key. You must generate multiple keys with `tarsnap-keygen(1)`, and then generate write only keys from those.

The keyfile name should be given as a string and not a path, to avoid the key being copied into the Nix store.

**Type:** `string`

**Default:**

```nix
config.services.tarsnap.keyfile
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.lowmem`

Reduce memory consumption by not caching small files. Possibly beneficial if the average file size is smaller than 1 MB and the number of files is lower than the total amount of RAM in KB.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.maxbw`

Abort archival if upstream bandwidth usage in bytes exceeds this threshold.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.maxbwRateDown`

Download bandwidth rate limit in bytes.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
50 * 1000
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.maxbwRateUp`

Upload bandwidth rate limit in bytes.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
25 * 1000
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.nodump`

Exclude files with the `nodump` flag.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.period`

Create archive at this interval.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"01:15"
```

**Example:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.printStats`

Print global archive statistics upon completion. The output is available via `systemctl status tarsnap-archive-name`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.verbose`

Whether to produce verbose logging output.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.archives.<name>.verylowmem`

Reduce memory consumption by a factor of 2 beyond what `lowmem` does, at the cost of significantly slowing down the archiving process.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)

## `services.tarsnap.keyfile`

The keyfile which associates this machine with your tarsnap account. Create the keyfile with `tarsnap-keygen`.

Note that each individual archive (specified below) may also have its own individual keyfile specified. Tarsnap does not allow multiple concurrent backups with the same cache directory and key (starting a new backup will cause another one to fail). If you have multiple archives specified, you should either spread out your backups to be far apart, or specify a separate key for each archive. By default every archive defaults to using `"/root/tarsnap.key"`.

It's recommended for backups that you generate a key for every archive using `tarsnap-keygen(1)`, and then generate a write-only tarsnap key using `tarsnap-keymgmt(1)`, and keep your master key(s) for a particular machine off-site.

The keyfile name should be given as a string and not a path, to avoid the key being copied into the Nix store.

**Type:** `string`

**Default:**

```nix
"/root/tarsnap.key"
```

**Declared in:** [nixos/modules/services/backup/tarsnap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/tarsnap.nix)
