---
title: "programs.delta"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/delta.html"
license: "MIT"
options: 5
---

# programs.delta

## `programs.delta.enable`

Whether to enable delta, a syntax highlighter for git diffs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/delta.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/delta.nix)

## `programs.delta.enableGitIntegration`

Whether to enable git integration for delta.

When enabled, delta will be configured as git's pager for `blame`, `diff`, `log`, and `show`, and as git's diff filter for interactive staging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/delta.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/delta.nix)

## `programs.delta.enableJujutsuIntegration`

Whether to enable jujutsu integration for delta.

When enabled, delta will be configured as jujutsus's pager, diff filter, and merge tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/delta.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/delta.nix)

## `programs.delta.package`

The delta package to use.

**Type:** `package`

**Default:**

```nix
pkgs.delta
```

**Declared in:** [home-manager/modules/programs/delta.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/delta.nix)

## `programs.delta.options`

Options to configure delta.

**Type:** `attribute set of (string or boolean or signed integer or attribute set of (string or boolean or signed integer))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  decorations = {
    commit-decoration-style = "bold yellow box ul";
    file-decoration-style = "none";
    file-style = "bold yellow ul";
  };
  features = "decorations";
  whitespace-error-style = "22 reverse";
}
```

**Declared in:** [home-manager/modules/programs/delta.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/delta.nix)
