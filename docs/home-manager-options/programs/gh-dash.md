---
title: "programs.gh-dash"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gh-dash.html"
license: "MIT"
options: 3
---

# programs.gh-dash

## `programs.gh-dash.enable`

Whether to enable GitHub CLI dashboard plugin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gh-dash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh-dash.nix)

## `programs.gh-dash.package`

The gh-dash package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.gh-dash
```

**Declared in:** [home-manager/modules/programs/gh-dash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh-dash.nix)

## `programs.gh-dash.settings`

Configuration written to `$XDG_CONFIG_HOME/gh-dash/config.yml`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  prSections = [
    {
      filters = "is:open author:@me";
      title = "My Pull Requests";
    }
  ];
}
```

**Declared in:** [home-manager/modules/programs/gh-dash.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh-dash.nix)
