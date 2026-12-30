---
title: "services.fusuma"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/fusuma.html"
license: "MIT"
options: 4
---

# services.fusuma

## `services.fusuma.enable`

Whether to enable the fusuma systemd service to automatically enable touchpad gesture.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/fusuma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fusuma.nix)

## `services.fusuma.package`

The fusuma package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fusuma
```

**Declared in:** [home-manager/modules/services/fusuma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fusuma.nix)

## `services.fusuma.extraPackages`

Extra packages needs to bring to the scope of fusuma service.

**Type:** `list of package`

**Default:**

```nix
pkgs.xdotool pkgs.coreutils pkgs.xprop
```

**Example:**

```nix
with pkgs; [ xdotool coreutils xprop ];
```

**Declared in:** [home-manager/modules/services/fusuma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fusuma.nix)

## `services.fusuma.settings`

YAML config that will override the default fusuma configuration.

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  threshold = {
    swipe = 0.1;
  };
  interval = {
    swipe = 0.7;
  };
  swipe = {
    "3" = {
      left = {
        # GNOME: Switch to left workspace
        command = "xdotool key ctrl+alt+Right";
      };
    };
  };
};
```

**Declared in:** [home-manager/modules/services/fusuma.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fusuma.nix)
