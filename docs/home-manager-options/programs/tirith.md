---
title: "programs.tirith"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tirith.html"
license: "MIT"
options: 7
---

# programs.tirith

## `programs.tirith.enable`

Whether to enable Tirith, a shell security monitor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tirith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tirith.nix)

## `programs.tirith.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tirith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tirith.nix)

## `programs.tirith.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tirith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tirith.nix)

## `programs.tirith.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tirith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tirith.nix)

## `programs.tirith.package`

The tirith package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tirith
```

**Declared in:** [home-manager/modules/programs/tirith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tirith.nix)

## `programs.tirith.allowlist`

List of allowed domains that bypass Tirith analysis. Written to `$XDG_CONFIG_HOME/tirith/allowlist`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "localhost"
]
```

**Declared in:** [home-manager/modules/programs/tirith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tirith.nix)

## `programs.tirith.policy`

Tirith policy configuration. Written to `$XDG_CONFIG_HOME/tirith/policy.yaml`.

See <https://github.com/sheeki03/tirith/blob/main/docs/cookbook.md> for policy examples.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  allow_bypass = true;
  fail_mode = "open";
  severity_overrides = {
    docker_untrusted_registry = "CRITICAL";
  };
  version = 1;
}
```

**Declared in:** [home-manager/modules/programs/tirith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tirith.nix)
