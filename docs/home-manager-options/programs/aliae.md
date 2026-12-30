---
title: "programs.aliae"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aliae.html"
license: "MIT"
options: 8
---

# programs.aliae

## `programs.aliae.enable`

Whether to enable aliae.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aliae.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aliae.nix)

## `programs.aliae.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/aliae.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aliae.nix)

## `programs.aliae.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/aliae.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aliae.nix)

## `programs.aliae.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/aliae.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aliae.nix)

## `programs.aliae.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/aliae.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aliae.nix)

## `programs.aliae.package`

The aliae package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.aliae
```

**Declared in:** [home-manager/modules/programs/aliae.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aliae.nix)

## `programs.aliae.configLocation`

Path where aliae should look for its config file. This doesn't override where Home-Manager places the generated config file. Changing this option could prevent aliae from using the settings defined in your Home-Manager configuration.

**Type:** `string`

**Default:**

```nix
${config.home.homeDirectory}/.aliae.yaml
```

**Example:**

```nix
"/Users/aliae/configs/aliae.yaml"
```

**Declared in:** [home-manager/modules/programs/aliae.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aliae.nix)

## `programs.aliae.settings`

Configuration settings for aliae. All the available options can be found here: <https://aliae.dev/docs/setup/configuration#example>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  alias = [
    {
      name = "a";
      value = "aliae";
    }
    {
      name = "hello-world";
      type = "function";
      value = "echo \"hello world\"";
    }
  ];
  env = [
    {
      name = "EDITOR";
      value = "code-insiders --wait";
    }
  ];
}
```

**Declared in:** [home-manager/modules/programs/aliae.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aliae.nix)
