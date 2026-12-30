---
title: "programs.foot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.foot"
license: "MIT"
options: 8
---

# programs.foot

## `programs.foot.enable`

Whether to enable foot terminal emulator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/foot](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/foot)

## `programs.foot.enableBashIntegration`

Whether to enable foot bash integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/foot](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/foot)

## `programs.foot.enableFishIntegration`

Whether to enable foot fish integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/foot](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/foot)

## `programs.foot.enableZshIntegration`

Whether to enable foot zsh integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/foot](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/foot)

## `programs.foot.package`

The foot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.foot
```

**Declared in:** [nixos/modules/programs/foot](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/foot)

## `programs.foot.settings`

Configuration for foot terminal emulator. Further information can be found in `man 5 foot.ini`.

Global configuration has to be written under the \[main\] section.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  main = {
    font = "FreeMono:size=12";
  };
  scrollback = {
    lines = 100000;
  };
}
```

**Declared in:** [nixos/modules/programs/foot](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/foot)

## `programs.foot.theme`

Theme name. Check <https://codeberg.org/dnkl/foot/src/branch/master/themes> for available themes.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"aeroroot"
```

**Declared in:** [nixos/modules/programs/foot](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/foot)

## `programs.foot.xdg.serverAutostart`

Whether to enable starting the foot server via xdg-autostart.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/foot](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/foot)
