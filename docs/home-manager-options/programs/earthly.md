---
title: "programs.earthly"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/earthly.html"
license: "MIT"
options: 3
---

# programs.earthly

## `programs.earthly.enable`

Whether to enable earthly.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/earthly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/earthly.nix)

## `programs.earthly.package`

The earthly package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.earthly
```

**Declared in:** [home-manager/modules/programs/earthly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/earthly.nix)

## `programs.earthly.settings`

Configuration written to ~/.earthly/config.yml file. See https://docs.earthly.dev/docs/earthly-config for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
global = {
  disable_analytics = true;
  disable_log_sharing = true;
};
```

**Declared in:** [home-manager/modules/programs/earthly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/earthly.nix)
