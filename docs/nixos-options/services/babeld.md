---
title: "services.babeld"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.babeld"
license: "MIT"
options: 4
---

# services.babeld

## `services.babeld.enable`

Whether to enable the babeld network routing daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/babeld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/babeld.nix)

## `services.babeld.extraConfig`

Options that will be copied to babeld.conf. See `babeld(8)` for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/babeld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/babeld.nix)

## `services.babeld.interfaceDefaults`

A set describing default parameters for babeld interfaces. See `babeld(8)` for options.

**Type:** `null or (attribute set of unspecified value)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  split-horizon = true;
  type = "tunnel";
}
```

**Declared in:** [nixos/modules/services/networking/babeld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/babeld.nix)

## `services.babeld.interfaces`

A set describing babeld interfaces. See `babeld(8)` for options.

**Type:** `attribute set of attribute set of unspecified value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  enp0s2 = {
    hello-interval = 5;
    split-horizon = "auto";
    type = "wired";
  };
}
```

**Declared in:** [nixos/modules/services/networking/babeld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/babeld.nix)
