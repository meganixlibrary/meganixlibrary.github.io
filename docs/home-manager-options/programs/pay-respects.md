---
title: "programs.pay-respects"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pay-respects.html"
license: "MIT"
options: 8
---

# programs.pay-respects

## `programs.pay-respects.enable`

Whether to enable pay-respects.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pay-respects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pay-respects.nix)

## `programs.pay-respects.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pay-respects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pay-respects.nix)

## `programs.pay-respects.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pay-respects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pay-respects.nix)

## `programs.pay-respects.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pay-respects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pay-respects.nix)

## `programs.pay-respects.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pay-respects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pay-respects.nix)

## `programs.pay-respects.package`

The pay-respects package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pay-respects
```

**Declared in:** [home-manager/modules/programs/pay-respects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pay-respects.nix)

## `programs.pay-respects.options`

List of options to pass to pay-respects \<shell>.

**Type:** `list of string`

**Default:**

```nix
[
  "--alias"
]
```

**Example:**

```nix
[
  "--alias"
  "f"
]
```

**Declared in:** [home-manager/modules/programs/pay-respects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pay-respects.nix)

## `programs.pay-respects.rules`

Runtime rule files written to `$XDG_CONFIG_HOME/pay-respects/rules/<name>.toml`.

Attribute names map to filenames. For example, setting `rules.cargo = { ... };` creates `$XDG_CONFIG_HOME/pay-respects/rules/cargo.toml`. The filename must match the command name, except for `_PR_GENERAL`.

See <https://github.com/iffse/pay-respects/blob/main/rules.md> for runtime rule syntax and behavior.

Note that these rules are only applied when the runtime-rules module is available to `pay-respects`.

**Type:** `attribute set of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cargo = {
    command = "cargo";
    match_err = [
      {
        pattern = [ "run `cargo init` to initialize a new rust project" ];
        suggest = [ "cargo init" ];
      }
    ];
  };

  _PR_GENERAL = {
    match_err = [
      {
        pattern = [ "permission denied" ];
        suggest = [
          "#[executable(sudo), !cmd_contains(sudo)]\nsudo {{command}}"
        ];
      }
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/pay-respects.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pay-respects.nix)
