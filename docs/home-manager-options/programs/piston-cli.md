---
title: "programs.piston-cli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/piston-cli.html"
license: "MIT"
options: 3
---

# programs.piston-cli

## `programs.piston-cli.enable`

Whether to enable piston-cli, code runner.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/piston-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/piston-cli.nix)

## `programs.piston-cli.package`

The piston-cli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.piston-cli
```

**Declared in:** [home-manager/modules/programs/piston-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/piston-cli.nix)

## `programs.piston-cli.settings`

Configuration written to `$XDG_CONFIG_HOME/piston-cli/config.yml`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  box_style = "MINIMAL_DOUBLE_HEAD";
  prompt_continuation = "...";
  prompt_start = ">>>";
  theme = "emacs";
}
```

**Declared in:** [home-manager/modules/programs/piston-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/piston-cli.nix)
