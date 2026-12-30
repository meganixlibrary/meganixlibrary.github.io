---
title: "programs.npm"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/npm.html"
license: "MIT"
options: 3
---

# programs.npm

## `programs.npm.enable`

Whether to enable `npm` user config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/npm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/npm.nix)

## `programs.npm.package`

The nodejs package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.nodejs
```

**Example:**

```nix
nodejs_24
```

**Declared in:** [home-manager/modules/programs/npm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/npm.nix)

## `programs.npm.settings`

The user-specific npm configuration. See <https://docs.npmjs.com/cli/using-npm/config> and <https://docs.npmjs.com/cli/configuring-npm/npmrc> for more information.

**Type:** `attribute set of (INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{
  prefix = "\${HOME}/.npm";
}
```

**Example:**

```nix
{
  color = true;
  include = [
    "dev"
    "prod"
  ];
  init-license = "MIT";
  prefix = "${HOME}/.npm";
}
```

**Declared in:** [home-manager/modules/programs/npm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/npm.nix)
