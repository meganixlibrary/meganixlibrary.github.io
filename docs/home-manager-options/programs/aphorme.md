---
title: "programs.aphorme"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aphorme.html"
license: "MIT"
options: 3
---

# programs.aphorme

## `programs.aphorme.enable`

Whether to enable aphorme.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aphorme.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aphorme.nix)

## `programs.aphorme.package`

The aphorme package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.aphorme
```

**Declared in:** [home-manager/modules/programs/aphorme.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aphorme.nix)

## `programs.aphorme.settings`

Configuration settings for aphorme. All the available options can be found here: <https://github.com/Iaphetes/aphorme_launcher?tab=readme-ov-file#configuration>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  app_cfg = {
    paths = [
      "$HOME/Desktop"
    ];
  };
  gui_cfg = {
    font_size = 12;
    icon = true;
    ui_framework = "EGUI";
    window_size = [
      300
      300
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/aphorme.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aphorme.nix)
