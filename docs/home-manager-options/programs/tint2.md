---
title: "programs.tint2"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tint2.html"
license: "MIT"
options: 3
---

# programs.tint2

## `programs.tint2.enable`

Whether to enable tint2, a simple, unobtrusive and light panel for Xorg.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tint2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tint2.nix)

## `programs.tint2.package`

The tint2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tint2
```

**Declared in:** [home-manager/modules/programs/tint2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tint2.nix)

## `programs.tint2.extraConfig`

Commands for tint2 that will be add to the `tint2rc` file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/tint2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tint2.nix)
