---
title: "programs.sftpman"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sftpman.html"
license: "MIT"
options: 13
---

# programs.sftpman

## `programs.sftpman.enable`

Whether to enable sftpman, an application that handles sshfs/sftp file systems mounting.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.package`

The sftpman package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.sftpman
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.defaultSshKey`

Path to the SSH key to be used by default. Can be overridden per host.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts`

The sshfs mount configurations written to `$XDG_CONFIG_HOME/sftpman/mounts/`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.authType`

The authentication method to use.

**Type:** `one of "password", "publickey", "hostbased", "keyboard-interactive", "gssapi-with-mic", "authentication-agent"`

**Default:**

```nix
"publickey"
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.beforeMount`

Command to run before mounting.

**Type:** `string`

**Default:**

```nix
"true"
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.host`

The host to connect to.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.mountDestPath`

The path on the current machine where the remote path would be mounted.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.mountOptions`

Options to pass to sshfs.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.mountPoint`

The remote path to mount.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.port`

The port to connect to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
22
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.sshKey`

Path to the SSH key to use for authentication. Only applies if authMethod is `publickey`.

**Type:** `null or string`

**Default:**

```nix
config.programs.sftpman.defaultSshKey
```

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)

## `programs.sftpman.mounts.<name>.user`

The username to authenticate with.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sftpman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sftpman.nix)
