---
title: "programs.mergiraf"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mergiraf.html"
license: "MIT"
options: 4
---

# programs.mergiraf

## `programs.mergiraf.enable`

Whether to enable mergiraf.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mergiraf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mergiraf.nix)

## `programs.mergiraf.enableGitIntegration`

Whether to enable git integration for mergiraf.

When enabled, mergiraf will be configured as git's merge driver.

**Type:** `boolean`

**Default:**

```nix
"lib.versionOlder config.home.stateVersion \"26.05\""
```

**Declared in:** [home-manager/modules/programs/mergiraf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mergiraf.nix)

## `programs.mergiraf.enableJujutsuIntegration`

Whether to enable jujutsu integration for mergiraf.

When enabled, mergiraf will be configured as jujutsus's merge tool.

**Type:** `boolean`

**Default:**

```nix
"lib.versionOlder config.home.stateVersion \"26.05\""
```

**Declared in:** [home-manager/modules/programs/mergiraf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mergiraf.nix)

## `programs.mergiraf.package`

The mergiraf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mergiraf
```

**Declared in:** [home-manager/modules/programs/mergiraf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mergiraf.nix)
