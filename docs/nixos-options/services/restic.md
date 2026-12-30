---
title: "services.restic"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.restic"
license: "MIT"
options: 36
---

# services.restic

## `services.restic.backups`

Periodic backups to create with Restic.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  commandbackup = {
    command = [
      "\${lib.getExe pkgs.sudo}"
      "-u postgres"
      "\${pkgs.postgresql}/bin/pg_dumpall"
    ];
    environmentFile = "/etc/nixos/secrets/restic-environment";
    extraBackupArgs = [
      "--tag database"
    ];
    passwordFile = "/etc/nixos/secrets/restic-password";
    pruneOpts = [
      "--keep-daily 14"
      "--keep-weekly 4"
      "--keep-monthly 2"
      "--group-by tags"
    ];
    repository = "s3:example.com/mybucket";
  };
  localbackup = {
    exclude = [
      "/home/*/.cache"
    ];
    initialize = true;
    passwordFile = "/etc/nixos/secrets/restic-password";
    paths = [
      "/home"
    ];
    repository = "/mnt/backup-hdd";
  };
  remotebackup = {
    extraOptions = [
      "sftp.command='ssh backup@host -i /etc/nixos/secrets/backup-private-key -s sftp'"
    ];
    passwordFile = "/etc/nixos/secrets/restic-password";
    paths = [
      "/home"
    ];
    repository = "sftp:backup@host:/backups/home";
    timerConfig = {
      OnCalendar = "00:05";
      RandomizedDelaySec = "5h";
    };
  };
}
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.package`

The restic package to use.

**Type:** `package`

**Default:**

```nix
pkgs.restic
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.backupCleanupCommand`

A script that must run after finishing the backup process.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.backupPrepareCommand`

A script that must run before starting the backup process.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.checkOpts`

A list of options for 'restic check'.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--with-cache"
]
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.command`

Command to pass to --stdin-from-command. If null or an empty array, and `paths`/`dynamicFilesFrom` are also null, no backup command will be run.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "sudo"
  "-u"
  "postgres"
  "pg_dumpall"
]
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.createWrapper`

Whether to generate and add a script to the system path, that has the same environment variables set as the systemd service. This can be used to e.g. mount snapshots or perform other opterations, without having to manually specify most options.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.dynamicFilesFrom`

A script that produces a list of files to back up. The results of this command are given to the '--files-from' option. The result is merged with paths specified via `paths`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"find /home/matt/git -type d -name .git"
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.environmentFile`

file containing the credentials to access the repository, in the format of an EnvironmentFile as described by [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.exclude`

Patterns to exclude when backing up. See https://restic.readthedocs.io/en/latest/040_backup.html#excluding-files for details on syntax.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/var/cache"
  "/home/*/.cache"
  ".git"
]
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.extraBackupArgs`

Extra arguments passed to restic backup.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--cleanup-cache"
  "--exclude-file=/etc/nixos/restic-ignore"
]
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.extraOptions`

Extra extended options to be passed to the restic --option flag.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "sftp.command='ssh backup@192.168.1.100 -i /home/user/.ssh/id_rsa -s sftp'"
]
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.inhibitsSleep`

Prevents the system from sleeping while backing up.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.initialize`

Create the repository if it doesn't exist.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.noCache`

Disables local caching of repository data. May improve performance for local repositories.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.passwordFile`

Read the repository password from a file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nixos/restic-password"
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.paths`

Which paths to backup, in addition to ones specified via `dynamicFilesFrom`. If null or an empty array and `dynamicFilesFrom` is also null, no backup command will be run. This can be used to create a prune-only job.

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/var/lib/postgresql"
  "/home/user/backup"
]
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.progressFps`

Controls the frequency of progress reporting.

**Type:** `null or (nonnegative integer or floating point number, meaning >=0)`

**Default:**

```nix
null
```

**Example:**

```nix
0.1
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.pruneOpts`

A list of options (--keep-\* et al.) for 'restic forget --prune', to automatically prune old snapshots. The 'forget' command is run *after* the 'backup' command, so keep that in mind when constructing the --keep-\* options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--keep-daily 7"
  "--keep-weekly 5"
  "--keep-monthly 12"
  "--keep-yearly 75"
]
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.rcloneConfig`

Configuration for the rclone remote being used for backup. See the remote's specific options under rclone's docs at <https://rclone.org/docs/>. When specifying option names, use the "config" name specified in the docs. For example, to set `--b2-hard-delete` for a B2 remote, use `hard_delete = true` in the attribute set. Warning: Secrets set in here will be world-readable in the Nix store! Consider using the `rcloneConfigFile` option instead to specify secret values separately. Note that options set here will override those set in the config file.

**Type:** `null or (attribute set of (string or boolean))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  account = "xxx";
  hard_delete = true;
  key = "xxx";
  type = "b2";
}
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.rcloneConfigFile`

Path to the file containing rclone configuration. This file must contain configuration for the remote specified in this backup set and also must be readable by root. Options set in `rcloneConfig` will override those set in this file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.rcloneOptions`

Options to pass to rclone to control its behavior. See <https://rclone.org/docs/#options> for available options. When specifying option names, strip the leading `--`. To set a flag such as `--drive-use-trash`, which does not take a value, set the value to the Boolean `true`.

**Type:** `null or (attribute set of (string or boolean))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  bwlimit = "10M";
  drive-use-trash = "true";
}
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.repository`

repository to backup to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"sftp:backup@192.168.1.100:/backups/‹name›"
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.repositoryFile`

Path to the file containing the repository location to backup to.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.runCheck`

Whether to run the `check` command with the provided `checkOpts` options.

**Type:** `boolean`

**Default:**

```nix
builtins.length config.services.backups.‹name›.checkOpts > 0
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.timerConfig`

When to run the backup. See [`systemd.timer(5)`](https://www.freedesktop.org/software/systemd/man/systemd.timer.html) for details. If null no timer is created and the backup will only run when explicitly started.

**Type:** `null or (attribute set of (systemd option))`

**Default:**

```nix
{
  OnCalendar = "daily";
  Persistent = true;
}
```

**Example:**

```nix
{
  OnCalendar = "00:05";
  Persistent = true;
  RandomizedDelaySec = "5h";
}
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.backups.<name>.user`

As which user the backup should run.

**Type:** `string`

**Default:**

```nix
"root"
```

**Example:**

```nix
"postgresql"
```

**Declared in:** [nixos/modules/services/backup/restic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic.nix)

## `services.restic.server.enable`

Whether to enable Restic REST Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)

## `services.restic.server.package`

The restic-rest-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.restic-rest-server
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)

## `services.restic.server.appendOnly`

Enable append only mode. This mode allows creation of new backups but prevents deletion and modification of existing backups. This can be useful when backing up systems that have a potential of being hacked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)

## `services.restic.server.dataDir`

The directory for storing the restic repository.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/restic"
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)

## `services.restic.server.extraFlags`

Extra commandline options to pass to Restic REST server.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)

## `services.restic.server.htpasswd-file`

The path to the servers .htpasswd file. Defaults to `${dataDir}/.htpasswd`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)

## `services.restic.server.listenAddress`

Listen on a specific IP address and port or unix socket.

**Type:** `string`

**Default:**

```nix
"8000"
```

**Example:**

```nix
"127.0.0.1:8080"
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)

## `services.restic.server.privateRepos`

Enable private repos. Grants access only when a subdirectory with the same name as the user is specified in the repository URL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)

## `services.restic.server.prometheus`

Enable Prometheus metrics at /metrics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/backup/restic-rest-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/restic-rest-server.nix)
