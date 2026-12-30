---
title: "services.cage"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cage"
license: "MIT"
options: 7
---

# services.cage

## `services.cage.enable`

Whether to enable cage kiosk service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/wayland/cage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/cage.nix)

## `services.cage.package`

The cage package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cage
```

**Declared in:** [nixos/modules/services/wayland/cage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/cage.nix)

## `services.cage.environment`

Additional environment variables to pass to Cage.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  WLR_LIBINPUT_NO_DEVICES = "1";
}
```

**Declared in:** [nixos/modules/services/wayland/cage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/cage.nix)

## `services.cage.extraArguments`

Additional command line arguments to pass to Cage.

**Type:** `list of string`

**Default:**

```nix
[]
```

**Example:**

```nix
[
  "-d"
]
```

**Declared in:** [nixos/modules/services/wayland/cage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/cage.nix)

## `services.cage.program`

Program to run in cage.

**Type:** `absolute path`

**Default:**

```nix
"${pkgs.xterm}/bin/xterm"
```

**Declared in:** [nixos/modules/services/wayland/cage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/cage.nix)

## `services.cage.restartIfChanged`

Whether to restart the 'cage-tty1' service when its configuration changes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/wayland/cage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/cage.nix)

## `services.cage.user`

User to log-in as.

**Type:** `string`

**Default:**

```nix
"demo"
```

**Declared in:** [nixos/modules/services/wayland/cage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/cage.nix)
