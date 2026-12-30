---
title: "programs.ec"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ec.html"
license: "MIT"
options: 3
---

# programs.ec

## `programs.ec.enable`

Whether to enable ec, 3-way terminal native Git merge conflict resolver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ec.nix)

## `programs.ec.enableGitIntegration`

Whether to enable git integration for ec.

When enabled, ec will be configured as git's merge tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/ec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ec.nix)

## `programs.ec.package`

The ec package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ec
```

**Declared in:** [home-manager/modules/programs/ec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ec.nix)
