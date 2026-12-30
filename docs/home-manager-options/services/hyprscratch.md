---
title: "services.hyprscratch"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/hyprscratch.html"
license: "MIT"
options: 4
---

# services.hyprscratch

## `services.hyprscratch.enable`

Whether to enable Hyprscratch, improved scratchpad functionality for Hyprland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/hyprscratch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprscratch.nix)

## `services.hyprscratch.package`

The hyprscratch package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprscratch
```

**Declared in:** [home-manager/modules/services/hyprscratch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprscratch.nix)

## `services.hyprscratch.settings`

Hyprscratch configuration written in Nix.

**Type:** `Hyprscratch configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # Optional globals that apply to all scratchpads
  daemon_options = "clean";
  global_options = "special";
  global_rules = "size 90% 90%";

  name = {
      # Mandatory fields
      command = "command";

      # At least one is mandatory, title takes priority
      title = "title";
      class = "class";

      # Optional fields
      options = "option1 option2 option3";
      rules = "rule1;rule2;rule3";
  };
}
```

**Declared in:** [home-manager/modules/services/hyprscratch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprscratch.nix)

## `services.hyprscratch.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Example:**

```nix
"hyprland-session.target"
```

**Declared in:** [home-manager/modules/services/hyprscratch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprscratch.nix)
