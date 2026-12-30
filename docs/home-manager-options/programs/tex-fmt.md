---
title: "programs.tex-fmt"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tex-fmt.html"
license: "MIT"
options: 3
---

# programs.tex-fmt

## `programs.tex-fmt.enable`

Whether to enable tex-fmt.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tex-fmt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tex-fmt.nix)

## `programs.tex-fmt.package`

The tex-fmt package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.tex-fmt
```

**Declared in:** [home-manager/modules/programs/tex-fmt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tex-fmt.nix)

## `programs.tex-fmt.settings`

Configuration written to `$XDG_CONFIG_HOME/tex-fmt/tex-fmt.toml` on Linux or `$HOME/Library/Application Support/tex-fmt/tex-fmt.toml` on Darwin. See <https://github.com/WGUNDERWOOD/tex-fmt> and <https://github.com/WGUNDERWOOD/tex-fmt/blob/master/tex-fmt.toml> for more information.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  lists = [ ];
  tabchar = "space";
  tabsize = 2;
  wrap = true;
}
```

**Declared in:** [home-manager/modules/programs/tex-fmt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tex-fmt.nix)
