---
title: "programs.darcs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/darcs.html"
license: "MIT"
options: 5
---

# programs.darcs

## `programs.darcs.enable`

Whether to enable darcs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/darcs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/darcs.nix)

## `programs.darcs.package`

The darcs package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.darcs
```

**Declared in:** [home-manager/modules/programs/darcs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/darcs.nix)

## `programs.darcs.author`

If this list has a single entry, it will be used as the author when you record a patch. If there are multiple entries, Darcs will prompt you to choose one of them.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "Fred Bloggs <fred@example.net>"
]
```

**Declared in:** [home-manager/modules/programs/darcs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/darcs.nix)

## `programs.darcs.boring`

File patterns to ignore

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "^.idea$"
  ".iml$"
  "^.stack-work$"
]
```

**Declared in:** [home-manager/modules/programs/darcs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/darcs.nix)

## `programs.darcs.defaults`

Default values for Darcs commands.

See <https://darcs.net/Using/Configuration#defaults> for details.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  ALL ignore-times
''
```

**Declared in:** [home-manager/modules/programs/darcs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/darcs.nix)
