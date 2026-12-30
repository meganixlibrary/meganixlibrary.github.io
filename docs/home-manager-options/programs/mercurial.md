---
title: "programs.mercurial"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mercurial.html"
license: "MIT"
options: 8
---

# programs.mercurial

## `programs.mercurial.enable`

Whether to enable Mercurial.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mercurial.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mercurial.nix)

## `programs.mercurial.package`

The mercurial package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mercurial
```

**Declared in:** [home-manager/modules/programs/mercurial.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mercurial.nix)

## `programs.mercurial.aliases`

Mercurial aliases to define.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/mercurial.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mercurial.nix)

## `programs.mercurial.extraConfig`

Additional configuration to add.

**Type:** `(attribute set of anything) or strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/mercurial.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mercurial.nix)

## `programs.mercurial.ignores`

List of globs for files to be globally ignored.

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

**Declared in:** [home-manager/modules/programs/mercurial.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mercurial.nix)

## `programs.mercurial.ignoresRegexp`

List of regular expressions for files to be globally ignored.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "^.*~$"
  "^.*\\.swp$"
]
```

**Declared in:** [home-manager/modules/programs/mercurial.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mercurial.nix)

## `programs.mercurial.userEmail`

Default user email to use.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/mercurial.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mercurial.nix)

## `programs.mercurial.userName`

Default user name to use.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/mercurial.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mercurial.nix)
