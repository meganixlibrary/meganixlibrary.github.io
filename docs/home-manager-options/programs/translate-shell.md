---
title: "programs.translate-shell"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/translate-shell.html"
license: "MIT"
options: 3
---

# programs.translate-shell

## `programs.translate-shell.enable`

Whether to enable translate-shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/translate-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/translate-shell.nix)

## `programs.translate-shell.package`

The translate-shell package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.translate-shell
```

**Declared in:** [home-manager/modules/programs/translate-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/translate-shell.nix)

## `programs.translate-shell.settings`

Options to add to `$XDG_CONFIG_HOME/translate-shell/init.trans` file. See <https://github.com/soimort/translate-shell/wiki/Configuration> for options.

**Type:** `attribute set of (boolean or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  hl = "en";
  tl = [
    "es"
    "fr"
  ];
  verbose = true;
}
```

**Declared in:** [home-manager/modules/programs/translate-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/translate-shell.nix)
