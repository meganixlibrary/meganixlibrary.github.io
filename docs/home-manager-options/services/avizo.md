---
title: "services.avizo"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/avizo.html"
license: "MIT"
options: 3
---

# services.avizo

## `services.avizo.enable`

Whether to enable avizo, a simple notification daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/avizo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/avizo.nix)

## `services.avizo.package`

The avizo package to use.

**Type:** `package`

**Default:**

```nix
pkgs.avizo
```

**Example:**

```nix
pkgs.avizo.overrideAttrs (final: prev: {
  patchPhase = "cp ${./images}/*.png data/images/";
})
```

**Declared in:** [home-manager/modules/services/avizo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/avizo.nix)

## `services.avizo.settings`

The settings that will be written to the avizo configuration file.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default = {
    fade-in = 0.1;
    fade-out = 0.2;
    padding = 10;
    time = 1.0;
    y-offset = 0.5;
  };
}
```

**Declared in:** [home-manager/modules/services/avizo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/avizo.nix)
