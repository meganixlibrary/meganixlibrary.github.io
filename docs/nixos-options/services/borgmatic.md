---
title: "services.borgmatic"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.borgmatic"
license: "MIT"
options: 12
---

# services.borgmatic

## `services.borgmatic.enable`

Whether to enable borgmatic.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.enableConfigCheck`

Whether to enable checking all configurations during build time.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.configurations`

Set of borgmatic configurations, see <https://torsion.org/borgmatic/docs/reference/configuration/>

**Type:** `attribute set of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.configurations.<name>.repositories`

A required list of local or remote repositories with paths and optional labels (which can be used with the --repository flag to select a repository). Tildes are expanded. Multiple repositories are backed up to in sequence. Borg placeholders can be used. See the output of "borg help placeholders" for details. See ssh_command for SSH options like identity file or port. If systemd service is used, then add local repository paths in the systemd service file to the ReadWritePaths list.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    label = "backupserver";
    path = "ssh://user@backupserver/./sourcehostname.borg";
  }
  {
    label = "local";
    path = "/mnt/backup";
  }
]
```

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.configurations.<name>.repositories.*.label`

Label to the repository

**Type:** `string`

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.configurations.<name>.repositories.*.path`

Path to the repository

**Type:** `string`

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.configurations.<name>.source_directories`

List of source directories and files to backup. Globs and tildes are expanded. Do not backslash spaces in path names.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/home"
  "/etc"
  "/var/log/syslog*"
  "/home/user/path with spaces"
]
```

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.settings`

See <https://torsion.org/borgmatic/docs/reference/configuration/>

**Type:** `null or (open submodule of (YAML 1.1 value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.settings.repositories`

A required list of local or remote repositories with paths and optional labels (which can be used with the --repository flag to select a repository). Tildes are expanded. Multiple repositories are backed up to in sequence. Borg placeholders can be used. See the output of "borg help placeholders" for details. See ssh_command for SSH options like identity file or port. If systemd service is used, then add local repository paths in the systemd service file to the ReadWritePaths list.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    label = "backupserver";
    path = "ssh://user@backupserver/./sourcehostname.borg";
  }
  {
    label = "local";
    path = "/mnt/backup";
  }
]
```

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.settings.repositories.*.label`

Label to the repository

**Type:** `string`

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.settings.repositories.*.path`

Path to the repository

**Type:** `string`

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)

## `services.borgmatic.settings.source_directories`

List of source directories and files to backup. Globs and tildes are expanded. Do not backslash spaces in path names.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/home"
  "/etc"
  "/var/log/syslog*"
  "/home/user/path with spaces"
]
```

**Declared in:** [nixos/modules/services/backup/borgmatic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/borgmatic.nix)
