---
title: "services.x2goserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.x2goserver"
license: "MIT"
options: 5
---

# services.x2goserver

## `services.x2goserver.enable`

Enables the x2goserver module. NOTE: This will create a good amount of symlinks in `/usr/local/bin`

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/x2goserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/x2goserver.nix)

## `services.x2goserver.package`

The x2goserver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.x2goserver
```

**Declared in:** [nixos/modules/services/networking/x2goserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/x2goserver.nix)

## `services.x2goserver.nxagentDefaultOptions`

List of default nx agent options.

**Type:** `list of string`

**Default:**

```nix
[
  "-extension GLX"
  "-nolisten tcp"
]
```

**Declared in:** [nixos/modules/services/networking/x2goserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/x2goserver.nix)

## `services.x2goserver.settings`

x2goserver.conf ini configuration as nix attributes. See `x2goserver.conf(5)` for details

**Type:** `attribute set of (attribute set)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  superenicer = {
    "enable" = "yes";
    "idle-nice-level" = 19;
  };
  telekinesis = { "enable" = "no"; };
}
```

**Declared in:** [nixos/modules/services/networking/x2goserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/x2goserver.nix)

## `services.x2goserver.superenicer.enable`

Enables the SupeReNicer code in x2gocleansessions, this will renice suspended sessions to nice level 19 and renice them to level 0 if the session becomes marked as running again

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/x2goserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/x2goserver.nix)
