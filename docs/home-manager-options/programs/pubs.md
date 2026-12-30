---
title: "programs.pubs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pubs.html"
license: "MIT"
options: 3
---

# programs.pubs

## `programs.pubs.enable`

Whether to enable pubs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pubs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pubs.nix)

## `programs.pubs.package`

The pubs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pubs
```

**Declared in:** [home-manager/modules/programs/pubs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pubs.nix)

## `programs.pubs.extraConfig`

Configuration using syntax written to `$HOME/.pubsrc`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
[main]
pubsdir = ${config.home.homeDirectory}/.pubs
docsdir = ${config.home.homeDirectory}/.pubs/doc
doc_add = link
open_cmd = xdg-open

[plugins]
active = git,alias

[[alias]]

[[[la]]]
command = list -a
description = lists papers in lexicographic order

[[git]]
quiet = True
manual = False
force_color = False
''
```

**Declared in:** [home-manager/modules/programs/pubs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pubs.nix)
