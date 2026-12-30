---
title: "programs.gpg"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gpg.html"
license: "MIT"
options: 13
---

# programs.gpg

## `programs.gpg.enable`

Whether to enable GnuPG.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.package`

The gnupg package to use. Also used by the gpg-agent service.

**Type:** `null or package`

**Default:**

```nix
pkgs.gnupg
```

**Example:**

```nix
pkgs.gnupg24
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.dirmngrSettings`

Dirmngr configuration options. Available options are described in [ `dirmngr(1)` ](https://www.gnupg.org/documentation/manuals/gnupg/Dirmngr-Options.html)

**Type:** `attribute set of (string or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  allow-version-check = true;
  keyserver = "ldaps://ldap.example.com";
}
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.gpgsmSettings`

GPGSM configuration options. Available options are described in [ `gpgsm(1)` ](https://www.gnupg.org/documentation/manuals/gnupg/GPGSM-Options.html)

**Type:** `attribute set of (string or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  with-key-data = true;
}
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.homedir`

Directory to store keychains and configuration.

**Type:** `absolute path`

**Default:**

```nix
"${config.home.homeDirectory}/.gnupg"
```

**Example:**

```nix
"${config.xdg.dataHome}/gnupg"
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.mutableKeys`

If set to `true`, you may manage your keyring as a user using the `gpg` command. Upon activation, the keyring will have managed keys added without overwriting unmanaged keys.

If set to `false`, the path `$GNUPGHOME/pubring.kbx` will become an immutable link to the Nix store, denying modifications.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.mutableTrust`

If set to `true`, you may manage trust as a user using the `gpg` command. Upon activation, trusted keys have their trust set without overwriting unmanaged keys.

If set to `false`, the path `$GNUPGHOME/trustdb.gpg` will be *overwritten* on each activation, removing trust for any unmanaged keys. Be careful to make a backup of your old `trustdb.gpg` before switching to immutable trust!

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.publicKeys`

A list of public keys to be imported into GnuPG. Note, these key files will be copied into the world-readable Nix store.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ { source = ./pubkeys.txt; } ]
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.publicKeys.*.source`

Path of an OpenPGP public key file.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.publicKeys.*.text`

Text of an OpenPGP public key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.publicKeys.*.trust`

The amount of trust you have in the key ownership and the care the owner puts into signing other keys. The available levels are

- `unknown` or `1`

  I don't know or won't say.

- `never` or `2`

  I do **not** trust.

- `marginal` or `3`

  I trust marginally.

- `full` or `4`

  I trust fully.

- `ultimate` or `5`

  I trust ultimately.

See [Trust Values](https://www.gnupg.org/documentation/manuals/gnupg/Trust-Values.html) in the GnuPG manual for more.

**Type:** `null or one of "unknown", 1, "never", 2, "marginal", 3, "full", 4, "ultimate", 5`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.scdaemonSettings`

SCdaemon configuration options. Available options are described in [ `scdaemon(1)` ](https://www.gnupg.org/documentation/manuals/gnupg/Scdaemon-Options.html).

**Type:** `attribute set of (string or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  disable-ccid = true;
}
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)

## `programs.gpg.settings`

GnuPG configuration options. Available options are described in [ `gpg(1)` ](https://gnupg.org/documentation/manpage.html).

Note that lists are converted to duplicate keys.

**Type:** `attribute set of (string or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  no-comments = false;
  s2k-cipher-algo = "AES128";
}
```

**Declared in:** [home-manager/modules/programs/gpg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gpg.nix)
