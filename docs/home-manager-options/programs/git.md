---
title: "programs.git"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/git.html"
license: "MIT"
options: 22
---

# programs.git

## `programs.git.enable`

Whether to enable Git.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.package`

The git package to use. Use `pkgs.gitFull` to gain access to `git send-email` for instance.

**Type:** `null or package`

**Default:**

```nix
pkgs.git
```

**Example:**

```nix
pkgs.gitFull
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.attributes`

List of defining attributes set globally.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "*.pdf diff=pdf"
]
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.hooks`

Configuration helper for Git hooks. See <https://git-scm.com/docs/githooks> for reference.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  pre-commit = ./pre-commit-script;
}
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.ignores`

List of paths that should be globally ignored.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "*~"
  "*.swp"
]
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.includes`

List of configuration files to include.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    path = "~/path/to/config.inc";
  }
  {
    condition = "gitdir:~/src/dir";
    path = "~/path/to/conditional.inc";
  }
]
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.includes.*.condition`

Include this configuration only when `condition` matches. Allowed conditions are described in `git-config(1)`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.includes.*.contentSuffix`

Nix store name for the git configuration text file, when generating the configuration text from nix options.

**Type:** `string`

**Default:**

```nix
"gitconfig"
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.includes.*.contents`

Configuration to include. If empty then a path must be given.

This follows the configuration structure as described in `git-config(1)`.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  commit = {
    gpgSign = true;
  };
  user = {
    email = "bob@work.example.com";
    name = "Bob Work";
    signingKey = "1A2B3C4D5E6F7G8H";
  };
}
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.includes.*.path`

Path of the configuration file to include.

**Type:** `string or absolute path`

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.lfs.enable`

Whether to enable Git Large File Storage.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.lfs.package`

The git-lfs package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.git-lfs
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.lfs.skipSmudge`

Skip automatic downloading of objects on clone or pull. This requires a manual `git lfs pull` every time a new commit is checked out on your repository.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.maintenance.enable`

Enable the automatic `git maintenance`.

If you have SSH remotes, set [`programs.git.package`](#programsgitpackage) to a git version with SSH support (eg: `pkgs.gitFull`).

See <https://git-scm.com/docs/git-maintenance>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.maintenance.repositories`

Repositories on which `git maintenance` should run.

Should be a list of absolute paths.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.maintenance.timers`

Systemd timers to create for scheduled `git maintenance`.

Key is passed to `--schedule` argument in `git maintenance run` and value is passed to `Timer.OnCalendar` in `systemd.user.timers`.

**Type:** `attribute set of string`

**Default:**

```nix
{
  daily = "Tue..Sun *-*-* 0:53:00";
  hourly = "*-*-* 1..23:53:00";
  weekly = "Mon 0:53:00";
}
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.settings`

Configuration written to `$XDG_CONFIG_HOME/git/config`. This may be either a single attrset of Git settings or an ordered list of attrset fragments when repeated sections or explicit ordering matter.

See `git-config(1)` for details.

**Type:** `(attribute set of attribute set of (string or boolean or signed integer or list of (string or boolean or signed integer) or attribute set of (string or boolean or signed integer or list of (string or boolean or signed integer)))) or list of attribute set of attribute set of (string or boolean or signed integer or list of (string or boolean or signed integer) or attribute set of (string or boolean or signed integer or list of (string or boolean or signed integer)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
[
  {
    core = {
      whitespace = "trailing-space,space-before-tab";
    };
    url = {
      "ssh://git@host" = {
        insteadOf = "otherhost";
      };
    };
  }
  {
    credential = {
      "https://example.com" = {
        helper = "";
      };
    };
  }
  {
    credential = {
      "https://example.com" = {
        helper = "oauth";
      };
    };
  }
]
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.signing.allowedSigners`

SSH public keys trusted when verifying signed commits and tags.

Each line must follow the allowed signers format described in `ssh-keygen(1)`. When non-empty, the content is written to `$XDG_CONFIG_HOME/git/allowed_signers` and configured as Git's `gpg.ssh.allowedSignersFile` setting.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  user@example.com namespaces="git" ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAI...
''
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.signing.format`

The signing method to use when signing commits and tags. Valid values are `openpgp` (OpenPGP/GnuPG), `ssh` (SSH), and `x509` (X.509 certificates).

**Type:** `null or one of "openpgp", "ssh", "x509"`

**Default:**

```nix
if lib.versionAtLeast config.home.stateVersion "25.05" then null else "openpgp"
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.signing.key`

The default signing key fingerprint.

Set to `null` to let the signer decide what signing key to use depending on commit’s author.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.signing.signByDefault`

Whether commits and tags should be signed by default.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)

## `programs.git.signing.signer`

Path to signer binary to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/git.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git.nix)
