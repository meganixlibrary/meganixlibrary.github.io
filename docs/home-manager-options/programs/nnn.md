---
title: "programs.nnn"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nnn.html"
license: "MIT"
options: 12
---

# programs.nnn

## `programs.nnn.enable`

Whether to enable nnn.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.package`

The nnn package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nnn
```

**Example:**

```nix
pkgs.nnn.override { withNerdIcons = true; }
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.bookmarks`

Directory bookmarks.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  d = "~/Documents";
  D = "~/Downloads";
  p = "~/Pictures";
  v = "~/Videos";
};
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.extraPackages`

Extra packages available to nnn.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ ffmpegthumbnailer mediainfo sxiv ]
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.options`

Configuration options for `nnn`. See `nnn -h`

**Type:** `(list of string) or (attribute set of (boolean or signed integer or string)) convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  A = true;
  s = "session_name";
  t = 8;
}
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.plugins`

Manage nnn plugins.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.plugins.mappings`

Key mappings to the plugins.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  c = "fzcd";
  f = "finder";
  v = "imgview";
};
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.plugins.src`

Path to the plugin folder.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
(pkgs.fetchFromGitHub {
  owner = "jarun";
  repo = "nnn";
  rev = "v4.0";
  sha256 = "sha256-Hpc8YaJeAzJoEi7aJ6DntH2VLkoR6ToP6tPYn3llR7k=";
}) + "/plugins";
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)

## `programs.nnn.quitcd`

Whether to enable cd on quit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nnn.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nnn.nix)
