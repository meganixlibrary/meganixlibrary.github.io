---
title: "services.netatalk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.netatalk"
license: "MIT"
options: 4
---

# services.netatalk

## `services.netatalk.enable`

Whether to enable the Netatalk AFP fileserver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/netatalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/netatalk.nix)

## `services.netatalk.extmap`

File name extension mappings. See `extmap.conf(5)`. for more information.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/netatalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/netatalk.nix)

## `services.netatalk.port`

TCP port to be used for AFP.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
548
```

**Declared in:** [nixos/modules/services/network-filesystems/netatalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/netatalk.nix)

## `services.netatalk.settings`

Configuration for Netatalk. See `afp.conf(5)`.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Global = {
    "uam list" = "uams_guest.so";
  };
  Homes = {
    "basedir regex" = "/home";
    path = "afp-data";
  };
  example-volume = {
    path = "/srv/volume";
    "read only" = true;
  };
}
```

**Declared in:** [nixos/modules/services/network-filesystems/netatalk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/netatalk.nix)
