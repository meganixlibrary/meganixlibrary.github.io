---
title: "programs.nix-search-tv"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nix-search-tv.html"
license: "MIT"
options: 4
---

# programs.nix-search-tv

## `programs.nix-search-tv.enable`

Whether to enable nix-search-tv.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nix-search-tv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-search-tv.nix)

## `programs.nix-search-tv.enableTelevisionIntegration`

Enables integration with television. Creates a channel through `programs.television.channels.nix-search-tv`, which are set as defaults and can be overridden. See [programs.television.channels](television.md#programstelevisionchannels) for more information

**Type:** `boolean`

**Default:**

```nix
config.programs.television.enable
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nix-search-tv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-search-tv.nix)

## `programs.nix-search-tv.package`

The nix-search-tv package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.nix-search-tv
```

**Declared in:** [home-manager/modules/programs/nix-search-tv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-search-tv.nix)

## `programs.nix-search-tv.settings`

Configuration written to `$XDG_CONFIG_HOME/nix-search-tv/config.json`. See <https://github.com/3timeslazy/nix-search-tv?tab=readme-ov-file#configuration> for the full list of options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  indexes = [ "nixpkgs" "home-manager" "nixos" ];

  experimental = {
    render_docs_indexes = {
      nvf = "https://notashelf.github.io/nvf/options.html";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/nix-search-tv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nix-search-tv.nix)
