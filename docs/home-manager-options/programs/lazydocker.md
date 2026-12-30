---
title: "programs.lazydocker"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/lazydocker.html"
license: "MIT"
options: 3
---

# programs.lazydocker

## `programs.lazydocker.enable`

Whether to enable lazydocker, a simple terminal UI for both docker and docker compose.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lazydocker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazydocker.nix)

## `programs.lazydocker.package`

The lazydocker package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.lazydocker
```

**Declared in:** [home-manager/modules/programs/lazydocker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazydocker.nix)

## `programs.lazydocker.settings`

Configuration written to `$XDG_CONFIG_HOME/lazydocker/config.yml` on Linux or on Darwin if [`xdg.enable`](../xdg.md#xdgenable) is set, otherwise `~/Library/Application Support/jesseduffield/lazydocker/config.yml`. See <https://github.com/jesseduffield/lazydocker/blob/master/docs/Config.md> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  commandTemplates = {
    dockerCompose = "docker compose";
  };
}
```

**Example:**

```nix
{
  commandTemplates = {
    dockerCompose = "docker compose compose -f docker-compose.yml";
  };
  gui = {
    theme = {
      activeBorderColor = [
        "red"
        "bold"
      ];
      inactiveBorderColor = [
        "blue"
      ];
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/lazydocker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazydocker.nix)
