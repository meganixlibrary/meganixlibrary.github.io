---
title: "services.shpool"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/shpool.html"
license: "MIT"
options: 4
---

# services.shpool

## `services.shpool.enable`

Whether to enable shpool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/shpool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/shpool.nix)

## `services.shpool.package`

The shpool package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.shpool
```

**Declared in:** [home-manager/modules/services/shpool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/shpool.nix)

## `services.shpool.settings`

Configuration to use for shpool. See <https://github.com/shell-pool/shpool/blob/master/CONFIG.md> for available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  keybinding = [
    {
      action = "detach";
      binding = "Ctrl-a d";
    }
  ];
  motd = "never";
  prompt_prefix = "[$SHPOOL_SESSION_NAME]";
  session_restore_mode = {
    lines = 1000;
  };
}
```

**Declared in:** [home-manager/modules/services/shpool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/shpool.nix)

## `services.shpool.systemd`

Whether to enable systemd service and socket for shpool.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/shpool.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/shpool.nix)
