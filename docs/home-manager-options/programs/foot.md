---
title: "programs.foot"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/foot.html"
license: "MIT"
options: 5
---

# programs.foot

## `programs.foot.enable`

Whether to enable Foot terminal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/foot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foot.nix)

## `programs.foot.package`

The foot package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.foot
```

**Declared in:** [home-manager/modules/programs/foot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foot.nix)

## `programs.foot.server.enable`

Whether to enable Foot terminal server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/foot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foot.nix)

## `programs.foot.server.systemdTarget`

The systemd target that will automatically start the Foot server service.

When setting this value to `"sway-session.target"`, make sure to also enable [`wayland.windowManager.sway.systemd.enable`](../wayland/windowManager/sway.md#waylandwindowmanagerswaysystemdenable), otherwise the service may never be started.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Example:**

```nix
"sway-session.target"
```

**Declared in:** [home-manager/modules/programs/foot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foot.nix)

## `programs.foot.settings`

Configuration written to `$XDG_CONFIG_HOME/foot/foot.ini`. See <https://codeberg.org/dnkl/foot/src/branch/master/foot.ini> for a list of available options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  main = {
    dpi-aware = "yes";
    font = "Fira Code:size=11";
    term = "xterm-256color";
  };
  mouse = {
    hide-when-typing = "yes";
  };
}
```

**Declared in:** [home-manager/modules/programs/foot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foot.nix)
