---
title: "programs.rbenv"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rbenv.html"
license: "MIT"
options: 8
---

# programs.rbenv

## `programs.rbenv.enable`

Whether to enable rbenv.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rbenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbenv.nix)

## `programs.rbenv.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/rbenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbenv.nix)

## `programs.rbenv.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/rbenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbenv.nix)

## `programs.rbenv.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/rbenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbenv.nix)

## `programs.rbenv.package`

The rbenv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rbenv
```

**Declared in:** [home-manager/modules/programs/rbenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbenv.nix)

## `programs.rbenv.plugins`

rbenv plugins to install in `$HOME/.rbenv/plugins/`.

See <https://github.com/rbenv/rbenv/wiki/Plugins> for the full list of plugins.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "ruby-build";
    src = pkgs.fetchFromGitHub {
      owner = "rbenv";
      repo = "ruby-build";
      rev = "v20221225";
      hash = "sha256-Kuq0Z1kh2mvq7rHEgwVG9XwzR5ZUtU/h8SQ7W4/mBU0=";
    };
  }
]
```

**Declared in:** [home-manager/modules/programs/rbenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbenv.nix)

## `programs.rbenv.plugins.*.name`

Name of the plugin.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/rbenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbenv.nix)

## `programs.rbenv.plugins.*.src`

Path to the plugin folder.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/programs/rbenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rbenv.nix)
