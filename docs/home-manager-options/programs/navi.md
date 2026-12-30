---
title: "programs.navi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/navi.html"
license: "MIT"
options: 6
---

# programs.navi

## `programs.navi.enable`

Whether to enable Navi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/navi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/navi.nix)

## `programs.navi.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/navi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/navi.nix)

## `programs.navi.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/navi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/navi.nix)

## `programs.navi.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/navi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/navi.nix)

## `programs.navi.package`

The navi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.navi
```

**Declared in:** [home-manager/modules/programs/navi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/navi.nix)

## `programs.navi.settings`

Configuration written to `$XDG_CONFIG_HOME/navi/config.yaml` on Linux or `$HOME/Library/Application Support/navi/config.yaml` on Darwin. See <https://github.com/denisidoro/navi/blob/master/docs/configuration/README.md> for more information.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cheats = {
    paths = [
      "~/cheats/"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/navi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/navi.nix)
