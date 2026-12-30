---
title: "programs.infat"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/infat.html"
license: "MIT"
options: 6
---

# programs.infat

## `programs.infat.enable`

Whether to enable infat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/infat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/infat.nix)

## `programs.infat.package`

The infat package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.infat
```

**Declared in:** [home-manager/modules/programs/infat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/infat.nix)

## `programs.infat.autoActivate`

Auto-activation settings for infat.

For backwards compatibility, this option also accepts a boolean. Boolean values are deprecated; use [`programs.infat.autoActivate.enable`](#programsinfatautoactivateenable) instead.

**Type:** `(submodule) or boolean convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  enable = true;
  extraArgs = [
    "--robust"
    "--quiet"
  ];
}
```

**Declared in:** [home-manager/modules/programs/infat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/infat.nix)

## `programs.infat.autoActivate.enable`

Automatically activate infat on startup. This is useful if you want to use infat as a default application handler for certain file types. If you don't want this, set this to false. This option is only effective if `settings` is set.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/infat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/infat.nix)

## `programs.infat.autoActivate.extraArgs`

Additional arguments to pass when auto-activating infat. This can be used to customize the behavior of infat when it is auto-activated on startup. Call `infat --help` for more information on available arguments. If [`programs.infat.settings`](#programsinfatsettings) is set, `config` will be added automatically. Otherwise you can set `config` to point to a custom configuration file.

**Type:** `list of string`

**Default:**

```nix
[
  "--robust"
]
```

**Example:**

```nix
[
  "--robust"
  "--quiet"
]
```

**Declared in:** [home-manager/modules/programs/infat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/infat.nix)

## `programs.infat.settings`

Configuration written to `$XDG_CONFIG_HOME/infat/config.toml`.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  extensions = {
    html = "Safari";
    md = "TextEdit";
    pdf = "Preview";
  };
  schemes = {
    mailto = "Mail";
    web = "Safari";
  };
  types = {
    plain-text = "VSCode";
  };
}
```

**Declared in:** [home-manager/modules/programs/infat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/infat.nix)
