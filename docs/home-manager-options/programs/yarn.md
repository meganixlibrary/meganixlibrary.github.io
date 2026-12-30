---
title: "programs.yarn"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/yarn.html"
license: "MIT"
options: 2
---

# programs.yarn

## `programs.yarn.enable`

Whether to enable management of yarn config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/yarn](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yarn)

## `programs.yarn.settings`

Available configuration options for yarn see: <https://yarnpkg.com/configuration/yarnrc>

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  httpProxy = "http://proxy.example.org:3128";
  httpsProxy = "http://proxy.example.org:3128";
}
```

**Declared in:** [home-manager/modules/programs/yarn](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yarn)
