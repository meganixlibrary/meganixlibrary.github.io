---
title: "services.duplicity"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.duplicity"
license: "MIT"
options: 14
---

# services.duplicity

## `services.duplicity.enable`

Whether to enable backups with duplicity.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.cleanup.maxAge`

If non-null, delete all backup sets older than the given time. Old backup sets will not be deleted if backup sets newer than time depend on them.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"6M"
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.cleanup.maxFull`

If non-null, delete all backups sets that are older than the count:th last full backup (in other words, keep the last count full backups and associated incremental sets).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
2
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.cleanup.maxIncr`

If non-null, delete incremental sets of all backups sets that are older than the count:th last full backup (in other words, keep only old full backups and not their increments).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
1
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.exclude`

List of paths to exclude from backups. See the FILE SELECTION section in `duplicity(1)` for details on the syntax.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.excludeFileList`

File containing newline-separated list of paths to exclude into the backups. See the FILE SELECTION section in `duplicity(1)` for details on the syntax.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/fileList.txt"
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.extraFlags`

Extra command-line flags passed to duplicity. See `duplicity(1)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--backend-retry-delay"
  "100"
]
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.frequency`

Run duplicity with the given frequency (see [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for the format). If null, do not run automatically.

**Type:** `null or string`

**Default:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.fullIfOlderThan`

If `"never"` (the default) always do incremental backups (the first backup will be a full backup, of course). If `"always"` always do full backups. Otherwise, this must be a string representing a duration. Full backups will be made when the latest full backup is older than this duration. If this is not the case, an incremental backup is performed.

**Type:** `string`

**Default:**

```nix
"never"
```

**Example:**

```nix
"1M"
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.include`

List of paths to include into the backups. See the FILE SELECTION section in `duplicity(1)` for details on the syntax.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/home"
]
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.includeFileList`

File containing newline-separated list of paths to include into the backups. See the FILE SELECTION section in `duplicity(1)` for details on the syntax.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/fileList.txt"
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.root`

Root directory to backup.

**Type:** `absolute path`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.secretFile`

Path of a file containing secrets (gpg passphrase, access key...) in the format of EnvironmentFile as described by [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html). For example:

```
PASSPHRASE=«...»
AWS_ACCESS_KEY_ID=«...»
AWS_SECRET_ACCESS_KEY=«...»
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)

## `services.duplicity.targetUrl`

Target url to backup to. See the URL FORMAT section in `duplicity(1)` for supported urls.

**Type:** `string`

**Example:**

```nix
"s3://host:port/prefix"
```

**Declared in:** [nixos/modules/services/backup/duplicity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/duplicity.nix)
