---
title: "programs.atool"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/atool.html"
license: "MIT"
options: 5
---

# programs.atool

## `programs.atool.enable`

Whether to enable atool a commandline archive manager..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/atool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atool.nix)

## `programs.atool.package`

The atool package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.atool
```

**Declared in:** [home-manager/modules/programs/atool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atool.nix)

## `programs.atool.extraPackages`

Extra packages for atool.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
# all supported archive backends
with pkgs; [ bzip2 cpio gnutar gzip lhasa lzop p7zip unrar-free unzip xz zip ]
```

**Declared in:** [home-manager/modules/programs/atool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atool.nix)

## `programs.atool.finalPackage`

Final atool package bundled with extraPackages.

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/programs/atool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atool.nix)

## `programs.atool.settings`

atool settings to generate `~/.atoolrc`.

**Type:** `attribute set of (string or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  path_unrar = "unrar-free";
}
```

**Declared in:** [home-manager/modules/programs/atool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atool.nix)
