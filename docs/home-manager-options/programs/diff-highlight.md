---
title: "programs.diff-highlight"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/diff-highlight.html"
license: "MIT"
options: 3
---

# programs.diff-highlight

## `programs.diff-highlight.enable`

Enable the contrib `diff-highlight` syntax highlighter. See <https://github.com/git/git/blob/master/contrib/diff-highlight/README>,

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/diff-highlight.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/diff-highlight.nix)

## `programs.diff-highlight.enableGitIntegration`

Whether to enable git integration for diff-highlight.

When enabled, diff-highlight will be configured as git's pager for `diff`, `log`, and `show`, and as git's diff filter for interactive staging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/diff-highlight.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/diff-highlight.nix)

## `programs.diff-highlight.pagerOpts`

Arguments to be passed to `less`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--tabs=4"
  "-RFX"
]
```

**Declared in:** [home-manager/modules/programs/diff-highlight.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/diff-highlight.nix)
