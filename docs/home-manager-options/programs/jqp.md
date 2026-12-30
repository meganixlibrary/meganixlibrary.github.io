---
title: "programs.jqp"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/jqp.html"
license: "MIT"
options: 3
---

# programs.jqp

## `programs.jqp.enable`

Whether to enable jqp, jq playground.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/jqp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jqp.nix)

## `programs.jqp.package`

The jqp package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.jqp
```

**Declared in:** [home-manager/modules/programs/jqp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jqp.nix)

## `programs.jqp.settings`

Jqp configuration

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  theme = {
    chromaStyleOverrides = {
      kc = "#009900 underline";
    };
    name = "monokai";
  };
}
```

**Declared in:** [home-manager/modules/programs/jqp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jqp.nix)
