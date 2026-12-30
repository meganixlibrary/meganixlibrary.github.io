---
title: "programs.pistol"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pistol.html"
license: "MIT"
options: 6
---

# programs.pistol

## `programs.pistol.enable`

Whether to enable file previewer for terminal file managers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pistol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pistol.nix)

## `programs.pistol.package`

The pistol package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.pistol
```

**Declared in:** [home-manager/modules/programs/pistol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pistol.nix)

## `programs.pistol.associations`

Associations written to the Pistol configuration at `$XDG_CONFIG_HOME/pistol/pistol.conf`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    command = "bat %pistol-filename%";
    mime = "application/json";
  }
  {
    command = "hexyl %pistol-filename%";
    mime = "application/*";
  }
  {
    command = "sh: bat --paging=never --color=always %pistol-filename% | head -8";
    fpath = ".*.md$";
  }
]
```

**Declared in:** [home-manager/modules/programs/pistol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pistol.nix)

## `programs.pistol.associations.*.command`

Preview command for files matched by this association.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/pistol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pistol.nix)

## `programs.pistol.associations.*.fpath`

File path regex that this association should match.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/pistol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pistol.nix)

## `programs.pistol.associations.*.mime`

Mime type regex that this association should match.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/pistol.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pistol.nix)
