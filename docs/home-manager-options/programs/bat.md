---
title: "programs.bat"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/bat.html"
license: "MIT"
options: 10
---

# programs.bat

## `programs.bat.enable`

Whether to enable bat, a cat clone with wings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.package`

The bat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bat
```

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.config`

Bat configuration.

**Type:** `attribute set of (string or list of string or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  map-syntax = [
    "*.jenkinsfile:Groovy"
    "*.props:Java Properties"
  ];
  pager = "less -FR";
  theme = "TwoDark";
}
```

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.extraPackages`

Additional bat packages to install.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.bat-extras; [ batdiff batman batgrep batwatch ];
```

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.syntaxes`

Additional syntaxes to provide.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gleam = {
    src = pkgs.fetchFromGitHub {
      owner = "molnarmark";
      repo = "sublime-gleam";
      rev = "2e761cdb1a87539d827987f997a20a35efd68aa9";
      hash = "sha256-Zj2DKTcO1t9g18qsNKtpHKElbRSc9nBRE2QBzRn9+qs=";
    };
    file = "syntax/gleam.sublime-syntax";
  };
}
```

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.syntaxes.<name>.file`

Subpath of the syntax file within the source, if needed.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.syntaxes.<name>.src`

Path to the syntax folder.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.themes`

Additional themes to provide.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dracula = {
    src = pkgs.fetchFromGitHub {
      owner = "dracula";
      repo = "sublime"; # Bat uses sublime syntax for its themes
      rev = "26c57ec282abcaa76e57e055f38432bd827ac34e";
      sha256 = "019hfl4zbn4vm4154hh3bwk6hm7bdxbr1hdww83nabxwjn99ndhv";
    };
    file = "Dracula.tmTheme";
  };
}
```

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.themes.<name>.file`

Subpath of the theme file within the source, if needed.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)

## `programs.bat.themes.<name>.src`

Path to the theme folder.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/programs/bat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bat.nix)
