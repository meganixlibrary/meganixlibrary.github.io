---
title: "programs.rio"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rio.html"
license: "MIT"
options: 4
---

# programs.rio

## `programs.rio.enable`

Enable Rio, a terminal built to run everywhere, as a native desktop applications by Rust/WebGPU or even in the browsers powered by WebAssembly/WebGPU.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rio.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rio.nix)

## `programs.rio.package`

The rio package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.rio
```

**Declared in:** [home-manager/modules/programs/rio.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rio.nix)

## `programs.rio.settings`

Configuration written to `$XDG_CONFIG_HOME/rio/config.toml`. See <https://rioterm.com/docs/config> for options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/rio.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rio.nix)

## `programs.rio.themes`

Theme files written to `$XDG_CONFIG_HOME/rio/themes/`. See <https://rioterm.com/docs/config#building-your-own-theme> for supported values.

**Type:** `attribute set of (TOML value or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foobar.colors = {
    background = "#282a36";
    green = "#50fa7b";
    dim-green = "#06572f";
  };
}
```

**Declared in:** [home-manager/modules/programs/rio.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rio.nix)
