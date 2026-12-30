---
title: "programs.rclone"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rclone.html"
license: "MIT"
options: 19
---

# programs.rclone

## `programs.rclone.enable`

Whether to enable rclone.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.package`

The rclone package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rclone
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes`

An attribute set of remote configurations. Each remote consists of regular configuration options and optional secrets.

See <https://rclone.org/docs/> for more information on configuring specific remotes.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  b2 = {
    config = {
      type = "b2";
      hard_delete = true;
    };
    secrets = {
      # using sops
      account = config.sops.secrets.b2-acc-id.path;
      # using agenix
      key = config.age.secrets.b2-key.path;
    };
  };

  server.config = {
    type = "sftp";
    host = "server";
    user = "backup";
    key_file = "${home.homeDirectory}/.ssh/id_ed25519";
  };
}
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.config`

Regular configuration options as described in rclone's documentation <https://rclone.org/docs/>. When specifying options follow the formatting process outlined here <https://rclone.org/docs/#config-config-file>, namely:

- Remove the leading double-dash (--) from the rclone option name
- Replace hyphens (-) with underscores (\_)
- Convert to lowercase
- Use the resulting string as your configuration key

For example, the rclone option "--mega-hard-delete" would use "hard_delete" as the config key.

Security Note: Always use the `secrets` option for sensitive data instead of the `config` option to prevent exposing credentials to the world-readable Nix store.

**Type:** `An attribute set containing a remote type and options.`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  type = "mega"; # Required - specifies the remote type
  user = "you@example.com";
  hard_delete = true;
}
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.mounts`

An attribute set mapping remote file paths to their corresponding mount point configurations.

For each entry, to perform the equivalent of `rclone mount remote:path/to/files /path/to/local/mount` — as described in the rclone documentation <https://rclone.org/commands/rclone_mount/> — we create a key-value pair like this: `"path/to/files/on/remote" = { ... }`.

On macOS, FUSE mounts additionally require macFUSE (<https://osxfuse.github.io/>) to be installed and its system extension approved. Home Manager does not install macFUSE; rclone will surface a runtime error if it is missing. Alternatively, set `mountType` to `"nfsmount"` to mount via the system NFS client instead, which requires no additional software.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "path/to/files" = {
    enable = true;
    mountPoint = "/home/alice/rclone-mount";
    options = {
      dir-cache-time = "5000h";
      poll-interval = "10s";
      umask = "002";
      user-agent = "Laptop";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.mounts.<name>.enable`

Whether to enable this mount.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.mounts.<name>.autoMount`

Whether to enable automatically mounting the remote on login.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.mounts.<name>.logLevel`

Set the log level. See <https://rclone.org/docs/#logging> for more.

**Type:** `one of <null>, "ERROR", "NOTICE", "INFO", "DEBUG"`

**Default:**

```nix
null
```

**Example:**

```nix
"INFO"
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.mounts.<name>.mountPoint`

A local file path specifying the location of the mount point.

**Type:** `string`

**Default:**

```nix
null
```

**Example:**

```nix
"/home/alice/my-remote"
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.mounts.<name>.mountType`

Which rclone command performs the mount.

`mount` uses FUSE, which on macOS requires macFUSE and its kernel extension. `nfsmount` instead runs an in-process NFS server and mounts it via the system NFS client — no FUSE driver, kernel extension, or Recovery-mode security downgrade needed, making it the recommended type on macOS. See <https://rclone.org/commands/rclone_nfsmount/> for details and caveats.

For `nfsmount`, `nfs-cache-type = "disk"` is added to `options` by default (overridable) so that NFS file handles survive rclone restarts; the in-memory default would leave the kernel client with stale handles whenever the service is restarted.

On Linux, mounting NFS normally requires root, so `nfsmount` is primarily useful on Darwin.

**Type:** `one of "mount", "nfsmount"`

**Default:**

```nix
"mount"
```

**Example:**

```nix
"nfsmount"
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.mounts.<name>.options`

An attribute set of option values passed to the command. To set a boolean option, assign it `true` or `false`. See <https://nixos.org/manual/nixpkgs/stable/#function-library-lib.cli.toCommandLineShellGNU> for more details on the format.

Some caching options are set by default, namely `vfs-cache-mode = "full"` and `cache-dir`. These can be overridden if desired.

**Type:** `attribute set of (null or boolean or signed integer or floating point number or string)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.secrets`

Sensitive configuration values such as passwords, API keys, and tokens. These must be provided as file paths to the secrets, which will be read at activation time.

These values are expanded in a shell context within the rclone-config service (a systemd user service on Linux, a launchd agent on macOS), so you can use bash features like command substitution or variable expansion (e.g. "\${XDG_RUNTIME_DIR}" on Linux, as used by agenix).

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  password = "/run/secrets/password";
  api_key = config.age.secrets.api-key.path;
}
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.serve`

An attribute set mapping remote file paths to their corresponding serve configurations.

For each entry, to perform the equivalent of `rclone serve protocol remote:path/to/files` — as described in the rclone documentation <https://rclone.org/commands/rclone_serve/> — we create a key-value pair like this: `"path/to/files/on/remote" = { ... }`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "path/to/files" = {
    enable = true;
    protocol = "http";
    options = {
      addr = "127.0.0.1:3000";
      dir-cache-time = "5000h";
      poll-interval = "10s";
      umask = "002";
      user-agent = "Laptop";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.serve.<name>.enable`

Whether to enable serving this path.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.serve.<name>.autoStart`

Whether to enable automatically serving the remote on login.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.serve.<name>.logLevel`

Set the log level. See <https://rclone.org/docs/#logging> for more.

**Type:** `one of <null>, "ERROR", "NOTICE", "INFO", "DEBUG"`

**Default:**

```nix
null
```

**Example:**

```nix
"INFO"
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.serve.<name>.options`

An attribute set of option values passed to the command. To set a boolean option, assign it `true` or `false`. See <https://nixos.org/manual/nixpkgs/stable/#function-library-lib.cli.toCommandLineShellGNU> for more details on the format.

Some caching options are set by default, namely `vfs-cache-mode = "full"` and `cache-dir`. These can be overridden if desired.

**Type:** `attribute set of (null or boolean or signed integer or floating point number or string)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.remotes.<name>.serve.<name>.protocol`

The protocol to use when serving this path. See <https://rclone.org/commands/rclone_serve> for more.

**Type:** `one of "dlna", "docker", "ftp", "http", "nfs", "restic", "s3", "sftp", "webdav"`

**Example:**

```nix
"http"
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)

## `programs.rclone.requiresUnit`

The name of a systemd user service that must complete before the rclone configuration file is written.

This is typically used when secrets are managed by an external provisioner whose service must run before the secrets are accessible.

When using sops-nix or agenix, this value is set automatically to sops-nix.service or agenix.service, respectively. Set this manually if you use a different secret provisioner.

Read-only on non-systemd platforms (always null), since this option has no equivalent ordering primitive outside systemd. On macOS, the config-install launchd agent retries on failure (KeepAlive.Crashed), so it will succeed on a subsequent attempt once the secret-provisioner agent has materialized the secret files.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"agenix.service"
```

**Declared in:** [home-manager/modules/programs/rclone.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rclone.nix)
