---
title: "programs.posting"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/posting.html"
license: "MIT"
options: 4
---

# programs.posting

## `programs.posting.enable`

Whether to enable Posting.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/posting.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/posting.nix)

## `programs.posting.package`

The posting package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.posting
```

**Declared in:** [home-manager/modules/programs/posting.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/posting.nix)

## `programs.posting.settings`

Configuration written to `$XDG_CONFIG_HOME/posting/config.yaml`.

See <https://posting.sh/guide/configuration/> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  theme = "custom";
  layout = "horizontal";
  response = {
    prettify_json = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/posting.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/posting.nix)

## `programs.posting.themes`

Each theme is written to `$XDG_DATA_HOME/posting/themes/NAME.yaml`.

See <https://posting.sh/guide/themes/> for more information.

**Type:** `attribute set of (YAML 1.1 value or absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  custom = {
    name = "custom";
    primary = "#4e78c4";
    secondary = "#f39c12";
    accent = "#e74c3c";
    background = "#0e1726";
    surface = "#17202a";
    error = "#e74c3c";
    success = "#2ecc71";
    warning = "#f1c40f";
  };
}
```

**Declared in:** [home-manager/modules/programs/posting.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/posting.nix)
