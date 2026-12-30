---
title: "programs.man"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/man.html"
license: "MIT"
options: 6
---

# programs.man

## `programs.man.enable`

Whether to enable manual pages and the `man` command. This also includes "man" outputs of all `home.packages`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/man](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/man)

## `programs.man.package`

The `man` package to use.

**Type:** `null or package`

**Default:**

```nix
if pkgs.stdenv.hostPlatform.isDarwin && lib.versionAtLeast config.home.stateVersion "26.05" then
  null
else if cfg.man-db.enable then
  pkgs.man
else if cfg.mandoc.enable then
  pkgs.mandoc
else
  null;
```

**Declared in:** [home-manager/modules/programs/man](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/man)

## `programs.man.generateCaches`

Whether to generate the manual page index caches using `mandb(8)`. This allows searching for a page or keyword using utilities like `apropos(1)`.

This feature is disabled by default because it slows down building. If you don't mind waiting a few more seconds when Home Manager builds a new generation, you may safely enable this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/man](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/man)

## `programs.man.man-db.enable`

Whether to enable man-db as the man page viewer.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/man/man-db.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/man/man-db.nix)

## `programs.man.man-db.extraConfig`

Additional fields to be added to the end of the user manpath config file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  MANDATORY_MANPATH /usr/man
  SECTION 1 n l 8 3 0 2 3type 5 4 9 6 7
''
```

**Declared in:** [home-manager/modules/programs/man/man-db.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/man/man-db.nix)

## `programs.man.mandoc.enable`

Whether to enable mandoc as the man page viewer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/man/mandoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/man/mandoc.nix)
