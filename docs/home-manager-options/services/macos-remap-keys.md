---
title: "services.macos-remap-keys"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/macos-remap-keys.html"
license: "MIT"
options: 3
---

# services.macos-remap-keys

## `services.macos-remap-keys.enable`

Whether to enable macOS key remapping service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/macos-remap-keys](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/macos-remap-keys)

## `services.macos-remap-keys.keyboard`

Mapping of keyboard keys to remap

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Capslock = "Escape";
  SquareBracketOpen = "SquareBracketClose";
}
```

**Declared in:** [home-manager/modules/services/macos-remap-keys](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/macos-remap-keys)

## `services.macos-remap-keys.keypad`

Mapping of keypad keys to remap

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Enter = "Equal";
  Plus = "Minus";
}
```

**Declared in:** [home-manager/modules/services/macos-remap-keys](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/macos-remap-keys)
