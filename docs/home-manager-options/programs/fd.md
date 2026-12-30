---
title: "programs.fd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/fd.html"
license: "MIT"
options: 5
---

# programs.fd

## `programs.fd.enable`

Whether to enable fd, a simple, fast and user-friendly alternative to `find`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fd.nix)

## `programs.fd.package`

The fd package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.fd
```

**Declared in:** [home-manager/modules/programs/fd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fd.nix)

## `programs.fd.extraOptions`

Extra command line options passed to fd.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-ignore"
  "--absolute-path"
]
```

**Declared in:** [home-manager/modules/programs/fd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fd.nix)

## `programs.fd.hidden`

Search hidden files and directories (`--hidden` argument).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fd.nix)

## `programs.fd.ignores`

List of paths that should be globally ignored.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  ".git/"
  "*.bak"
]
```

**Declared in:** [home-manager/modules/programs/fd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fd.nix)
