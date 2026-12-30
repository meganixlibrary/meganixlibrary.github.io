---
title: "programs.ttyper"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ttyper.html"
license: "MIT"
options: 3
---

# programs.ttyper

## `programs.ttyper.enable`

Whether to enable ttyper, a terminal-based typing test.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ttyper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ttyper.nix)

## `programs.ttyper.package`

The ttyper package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ttyper
```

**Declared in:** [home-manager/modules/programs/ttyper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ttyper.nix)

## `programs.ttyper.settings`

Configuration written to `$XDG_CONFIG_HOME/ttyper/config.toml`. See <https://github.com/max-niederman/ttyper> for all available options, including supported languages and theme keys.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default_language = "english200";
  theme = {
    border_type = "rounded";
    prompt_correct = "green";
    prompt_incorrect = "red";
  };
}
```

**Declared in:** [home-manager/modules/programs/ttyper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ttyper.nix)
