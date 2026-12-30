---
title: "services.keyd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.keyd"
license: "MIT"
options: 6
---

# services.keyd

## `services.keyd.enable`

Whether to enable keyd, a key remapping daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/keyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/keyd.nix)

## `services.keyd.package`

The keyd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.keyd
```

**Declared in:** [nixos/modules/services/hardware/keyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/keyd.nix)

## `services.keyd.keyboards`

Configuration for one or more device IDs. Corresponding files in the /etc/keyd/ directory are created according to the name of the keys (like `default` or `externalKeyboard`).

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default = {
    ids = [ "*" ];
    settings = {
      main = {
        capslock = "overload(control, esc)";
      };
    };
  };
  externalKeyboard = {
    ids = [ "1ea7:0907" ];
    settings = {
      main = {
        esc = capslock;
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/hardware/keyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/keyd.nix)

## `services.keyd.keyboards.<name>.extraConfig`

Extra configuration that is appended to the end of the file. **Do not** write `ids` section here, use a separate option for it. You can use this option to define compound layers that must always be defined after the layer they are comprised.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  [control+shift]
  h = left
''
```

**Declared in:** [nixos/modules/services/hardware/keyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/keyd.nix)

## `services.keyd.keyboards.<name>.ids`

Device identifiers, as shown by `keyd(1)`.

**Type:** `list of string`

**Default:**

```nix
[
  "*"
]
```

**Example:**

```nix
[
  "*"
  "-0123:0456"
]
```

**Declared in:** [nixos/modules/services/hardware/keyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/keyd.nix)

## `services.keyd.keyboards.<name>.settings`

Configuration, except `ids` section, that is written to `/etc/keyd/<keyboard>.conf`. Appropriate names can be used to write non-alpha keys, for example "equal" instead of "=" sign (see <https://github.com/NixOS/nixpkgs/issues/236622>). See <https://github.com/rvaiya/keyd> how to configure.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  main = {
    capslock = "overload(control, esc)";
    rightalt = "layer(rightalt)";
  };
  rightalt = {
    h = "left";
    j = "down";
    k = "up";
    l = "right";
  };
}
```

**Declared in:** [nixos/modules/services/hardware/keyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/keyd.nix)
