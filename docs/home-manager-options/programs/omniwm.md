---
title: "programs.omniwm"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/omniwm.html"
license: "MIT"
options: 5
---

# programs.omniwm

## `programs.omniwm.enable`

Whether to enable OmniWM window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/omniwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/omniwm.nix)

## `programs.omniwm.package`

The omniwm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.omniwm
```

**Declared in:** [home-manager/modules/programs/omniwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/omniwm.nix)

## `programs.omniwm.launchd.enable`

Whether to manage OmniWM with a launchd agent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/omniwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/omniwm.nix)

## `programs.omniwm.launchd.keepAlive`

Whether the launchd agent should be kept alive.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/omniwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/omniwm.nix)

## `programs.omniwm.settings`

OmniWM settings written to `$XDG_CONFIG_HOME/omniwm/settings.toml`.

Either a path to a TOML file or an attrset that will be serialized to TOML. The path form is useful when the file is managed as a template (e.g. in a dotfiles repository), since OmniWM rewrites this file from its GUI and replaces symlinks with regular files.

See <https://github.com/BarutSRB/OmniWM> for configuration details.

**Type:** `absolute path or TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
# Attrset (serialized to TOML)
{
  general = {
    updateChecksEnabled = false;
  };
}

# Or a path to an existing TOML file
./omniwm-settings.toml
```

**Declared in:** [home-manager/modules/programs/omniwm.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/omniwm.nix)
