---
title: "programs.joshuto"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/joshuto.html"
license: "MIT"
options: 6
---

# programs.joshuto

## `programs.joshuto.enable`

Whether to enable joshuto file manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/joshuto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joshuto.nix)

## `programs.joshuto.package`

The joshuto package to use.

**Type:** `package`

**Default:**

```nix
pkgs.joshuto
```

**Declared in:** [home-manager/modules/programs/joshuto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joshuto.nix)

## `programs.joshuto.keymap`

Configuration written to `$XDG_CONFIG_HOME/joshuto/keymap.toml`.

See <https://github.com/kamiyaa/joshuto/blob/main/docs/configuration/keymap.toml.md> for the full list of options. Note that this option will overwrite any existing keybinds.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/joshuto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joshuto.nix)

## `programs.joshuto.mimetype`

Configuration written to `$XDG_CONFIG_HOME/joshuto/mimetype.toml`.

See <https://github.com/kamiyaa/joshuto/blob/main/docs/configuration/mimetype.toml.md> for the full list of options

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/joshuto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joshuto.nix)

## `programs.joshuto.settings`

Configuration written to `$XDG_CONFIG_HOME/joshuto/joshuto.toml`.

See <https://github.com/kamiyaa/joshuto/blob/main/docs/configuration/joshuto.toml.md> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/joshuto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joshuto.nix)

## `programs.joshuto.theme`

Configuration written to `$XDG_CONFIG_HOME/joshuto/theme.toml`.

See <https://github.com/kamiyaa/joshuto/blob/main/docs/configuration/theme.toml.md> for the full list of options

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/joshuto.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joshuto.nix)
