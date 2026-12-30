---
title: "programs.abook"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/abook.html"
license: "MIT"
options: 3
---

# programs.abook

## `programs.abook.enable`

Whether to enable Abook.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/abook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/abook.nix)

## `programs.abook.package`

The abook package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.abook
```

**Declared in:** [home-manager/modules/programs/abook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/abook.nix)

## `programs.abook.extraConfig`

Extra lines added to `$HOME/.config/abook/abookrc`. Available configuration options are described in the abook repository: <https://sourceforge.net/p/abook/git/ci/master/tree/sample.abookrc>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  field pager = Pager
  view CONTACT = name, email
  set autosave=true
''
```

**Declared in:** [home-manager/modules/programs/abook.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/abook.nix)
