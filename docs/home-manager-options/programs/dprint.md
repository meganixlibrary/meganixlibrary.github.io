---
title: "programs.dprint"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/dprint.html"
license: "MIT"
options: 3
---

# programs.dprint

## `programs.dprint.enable`

Whether to enable dprint: a code formatter for common filetypes like markdown, toml, yaml, and many more. See https://dprint.dev/ .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/dprint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dprint.nix)

## `programs.dprint.package`

The dprint package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.dprint
```

**Declared in:** [home-manager/modules/programs/dprint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dprint.nix)

## `programs.dprint.settings`

Settings to add to `$XDG_CONFIG_HOME/dprint/dprint.json`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  excludes = [
    "**/node_modules"
    "**/*-lock.json"
  ];
  plugins = [
    "https://plugins.dprint.dev/typescript-0.96.1.wasm"
    "${pkgs.dprint-plugins.g-plane-pretty_yaml}/plugin.wasm"
  ];
  json = { };
  malva = { };
  markdown = { };
  toml = { };
  typescript = { };
  yaml = { };
}
```

**Declared in:** [home-manager/modules/programs/dprint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/dprint.nix)
