---
title: "programs.mods"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mods.html"
license: "MIT"
options: 6
---

# programs.mods

## `programs.mods.enable`

Whether to enable mods.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mods.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mods.nix)

## `programs.mods.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mods.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mods.nix)

## `programs.mods.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mods.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mods.nix)

## `programs.mods.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mods.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mods.nix)

## `programs.mods.package`

The mods package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mods
```

**Declared in:** [home-manager/modules/programs/mods.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mods.nix)

## `programs.mods.settings`

Configuration written to `$XDG_CONFIG_HOME/mods/mods.yml`.

See <https://github.com/charmbracelet/mods/blob/main/config_template.yml> for the full list of options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    default-model = "llama3.2";
    apis = {
      ollama = {
        base-url = "http://localhost:11434/api";
        models = {
          "llama3.2" = {
            max-input-chars = 650000;
          };
        };
      };
    };
  }
''
```

**Declared in:** [home-manager/modules/programs/mods.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mods.nix)
