---
title: "programs.diff-so-fancy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/diff-so-fancy.html"
license: "MIT"
options: 4
---

# programs.diff-so-fancy

## `programs.diff-so-fancy.enable`

Whether to enable diff-so-fancy, a diff colorizer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/diff-so-fancy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/diff-so-fancy.nix)

## `programs.diff-so-fancy.enableGitIntegration`

Whether to enable git integration for diff-so-fancy.

When enabled, diff-so-fancy will be configured as git's pager for `diff`, `log`, and `show`, and as git's diff filter for interactive staging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/diff-so-fancy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/diff-so-fancy.nix)

## `programs.diff-so-fancy.pagerOpts`

Arguments to be passed to `less`.

**Type:** `list of string`

**Default:**

```nix
[
  "--tabs=4"
  "-RFX"
]
```

**Declared in:** [home-manager/modules/programs/diff-so-fancy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/diff-so-fancy.nix)

## `programs.diff-so-fancy.settings`

Options to configure diff-so-fancy. See <https://github.com/so-fancy/diff-so-fancy#configuration> for available options.

**Type:** `attribute set of (string or boolean or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  changeHunkIndicators = true;
  markEmptyLines = true;
  rulerWidth = 80;
  stripLeadingSymbols = true;
  useUnicodeRuler = true;
}
```

**Declared in:** [home-manager/modules/programs/diff-so-fancy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/diff-so-fancy.nix)
