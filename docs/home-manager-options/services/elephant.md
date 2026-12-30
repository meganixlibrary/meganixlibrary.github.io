---
title: "services.elephant"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/elephant.html"
license: "MIT"
options: 3
---

# services.elephant

## `services.elephant.enable`

Whether to enable elephant.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/elephant.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/elephant.nix)

## `services.elephant.package`

The elephant package to use.

**Type:** `package`

**Default:**

```nix
pkgs.elephant
```

**Example:**

```nix
pkgs.elephant.override {
  enabledProviders = [
    "desktopapplications"
    "runner"
  ];
}
```

**Declared in:** [home-manager/modules/services/elephant.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/elephant.nix)

## `services.elephant.settings`

Configuration settings for Elephant.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  providers = {
    default = [
      "desktopapplications"
      "runner"
    ];
  };
}
```

**Declared in:** [home-manager/modules/services/elephant.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/elephant.nix)
