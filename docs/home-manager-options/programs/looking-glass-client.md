---
title: "programs.looking-glass-client"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/looking-glass-client.html"
license: "MIT"
options: 3
---

# programs.looking-glass-client

## `programs.looking-glass-client.enable`

Whether to enable looking-glass-client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/looking-glass-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/looking-glass-client.nix)

## `programs.looking-glass-client.package`

The looking-glass-client package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.looking-glass-client
```

**Declared in:** [home-manager/modules/programs/looking-glass-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/looking-glass-client.nix)

## `programs.looking-glass-client.settings`

looking-glass-client settings.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  app = {
    allowDMA = true;
    shmFile = "/dev/kvmfr0";
  };
  input = {
    escapeKey = 62;
    rawMouse = true;
  };
  spice = {
    audio = true;
    enable = true;
  };
  win = {
    fullScreen = true;
    jitRender = true;
    showFPS = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/looking-glass-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/looking-glass-client.nix)
