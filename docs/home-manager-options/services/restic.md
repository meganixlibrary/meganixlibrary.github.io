---
title: "services.restic"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/restic.html"
license: "MIT"
options: 25
---

# services.restic

## `services.restic.enable`

Whether to enable restic.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups`

Backup configurations for Restic.

On Linux systems, a corresponding systemd user service (and optionally a systemd timer for automatic scheduling) will be created, along with a helper wrapper script.

On non-Linux platforms, only the helper wrapper script will be created.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.package`

The restic package to use.

**Type:** `package`

**Default:**

```nix
pkgs.restic
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.backupCleanupCommand`

A script that must run after finishing the backup process.

This option is only supported on linux.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.backupPrepareCommand`

A script that must run before starting the backup process.

This option is only supported on linux.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.checkOpts`

A list of options for 'restic check'.

This option is only supported on linux.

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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.createWrapper`

Whether to generate and add a script to the system path, that has the same environment variables set as the systemd service. This can be used to e.g. mount snapshots or perform other opterations, without having to manually specify most options.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.dynamicFilesFrom`

A script that produces a list of files to back up. The results of this command, along with the paths specified via `paths`, are given to the '--files-from' option.

This option is only supported on linux.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"find /home/alice/git -type d -name .git"
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.environmentFile`

A file containing the credentials to access the repository, in the format of an EnvironmentFile as described by [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html). See <https://restic.readthedocs.io/en/stable/030_preparing_a_new_repo.html> for the specific credentials you will need for your backend.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.exclude`

Patterns to exclude when backing up. See <https://restic.readthedocs.io/en/stable/040_backup.html#excluding-files> for details on syntax.

This option is only supported on linux.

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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.extraBackupArgs`

Extra arguments passed to restic backup.

This option is only supported on linux.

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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.extraOptions`

Extra extended options to be passed to the restic `-o` flag. See the restic documentation for more details.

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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.inhibitsSleep`

Prevents the system from sleeping while backing up. This uses systemd-inhibit to block system idling so you may need to enable polkitd with `security.polkit.enable`.

This option is only supported on linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.initialize`

Create the repository if it does not already exist.

This option is only supported on linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.passwordCommand`

Command which returns one of the repository's passwords. Since `PATH` is set in the systemd service you need to provide the absolute path to the executable.

Set exactly one of this option and [`services.restic.backups.<name>.passwordFile`](#servicesresticbackupsnamepasswordfile).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"${lib.getExe pkgs.gopass} show backups"
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.passwordFile`

A file containing the repository password.

Set exactly one of this option and [`services.restic.backups.<name>.passwordCommand`](#servicesresticbackupsnamepasswordcommand).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nixos/restic-password"
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.paths`

Paths to back up, alongside those defined by the `dynamicFilesFrom` option. If left empty and `dynamicFilesFrom` is also not specified, no backup command will be run. This can be used to create a prune-only job.

This option is only supported on linux.

**Type:** `list of string`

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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.pruneOpts`

A list of policy options for 'restic forget --prune', to automatically prune old snapshots. See <https://restic.readthedocs.io/en/latest/060_forget.html#removing-snapshots-according-to-a-policy> for a full list of options.

Note: The 'forget' command is run *after* the 'backup' command, so keep that in mind when constructing the --keep-\* options.

This option is only supported on linux.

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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.rcloneOptions`

Options to pass to rclone to control its behavior. See <https://rclone.org/docs/#options> for available options. When specifying option names, strip the leading `--`. To set a flag such as `--drive-use-trash`, which does not take a value, set the value to the Boolean `true`.

**Type:** `attribute set of (string or boolean or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bwlimit = "10M";
  drive-use-trash = true;
}
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.repository`

Repository to backup to. This should be in the form of a backend specification as detailed here <https://restic.readthedocs.io/en/stable/030_preparing_a_new_repo.html>.

If your using the rclone backend, you can configure your remotes with [`programs.rclone.remotes`](../programs/rclone.md#programsrcloneremotes) then use them in your backend specification.

Set exactly one of this option and [`services.restic.backups.<name>.repositoryFile`](#servicesresticbackupsnamerepositoryfile).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"sftp:backup@192.168.1.100:/backups/‹name›"
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.repositoryFile`

Path to a file containing the repository location to backup to. This should be in the same form as the `repository` option.

Set exactly one of this option and [`services.restic.backups.<name>.repository`](#servicesresticbackupsnamerepository).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.runCheck`

Whether to run 'restic check' with the provided `checkOpts` options. This option is only supported on linux.

**Type:** `boolean`

**Default:**

```nix
lib.length config.checkOpts > 0 || lib.length config.pruneOpts > 0
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.ssh-package`

The openssh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openssh
```

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)

## `services.restic.backups.<name>.timerConfig`

When to run the backup. See [`systemd.timer(5)`](https://www.freedesktop.org/software/systemd/man/systemd.timer.html) for details. If null no timer is created and the backup will only run when explicitly started.

This option is only supported on linux.

**Type:** `null or (attribute set of (boolean or signed integer or string or absolute path or list of (boolean or signed integer or string or absolute path)))`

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

**Declared in:** [home-manager/modules/services/restic.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/restic.nix)
