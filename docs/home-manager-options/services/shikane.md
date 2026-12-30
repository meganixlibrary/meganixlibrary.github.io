---
title: "services.shikane"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/shikane.html"
license: "MIT"
options: 3
---

# services.shikane

## `services.shikane.enable`

Whether to enable shikane, A dynamic output configuration tool that automatically detects and configures connected outputs based on a set of profiles..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/shikane.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/shikane.nix)

## `services.shikane.package`

The shikane package to use.

**Type:** `package`

**Default:**

```nix
pkgs.shikane
```

**Declared in:** [home-manager/modules/services/shikane.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/shikane.nix)

## `services.shikane.settings`

Configuration written to \<filename>\$XDG_CONFIG_HOME/shikane/config.toml\</filename>. \</para>\<para> See \<link xlink:href="https://gitlab.com/w0lff/shikane/-/blob/master/docs/shikane.5.man.md" /> for more information.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  profile = [
    {
      name = "external-monitor-default";
      output = [
        {
          enable = true;
          match = "eDP-1";
        }
        {
          enable = true;
          match = "HDMI-A-1";
          position = {
            x = 1920;
            y = 0;
          };
        }
      ];
    }
    {
      name = "builtin-monitor-only";
      output = [
        {
          enable = true;
          match = "eDP-1";
        }
      ];
    }
  ];
}
```

**Declared in:** [home-manager/modules/services/shikane.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/shikane.nix)
