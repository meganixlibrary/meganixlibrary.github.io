---
title: "services.pueue"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/pueue.html"
license: "MIT"
options: 3
---

# services.pueue

## `services.pueue.enable`

Whether to enable Pueue, CLI process scheduler and manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/pueue.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pueue.nix)

## `services.pueue.package`

The pueue package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.pueue
```

**Declared in:** [home-manager/modules/services/pueue.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pueue.nix)

## `services.pueue.settings`

Configuration written to `$XDG_CONFIG_HOME/pueue/pueue.yml`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  daemon = {
    default_parallel_tasks = 2;
  };
}
```

**Declared in:** [home-manager/modules/services/pueue.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pueue.nix)
