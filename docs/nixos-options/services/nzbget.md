---
title: "services.nzbget"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nzbget"
license: "MIT"
options: 5
---

# services.nzbget

## `services.nzbget.enable`

Whether to enable NZBGet, for downloading files from news servers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nzbget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbget.nix)

## `services.nzbget.package`

The nzbget package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nzbget
```

**Declared in:** [nixos/modules/services/misc/nzbget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbget.nix)

## `services.nzbget.group`

Group under which NZBGet runs

**Type:** `string`

**Default:**

```nix
"nzbget"
```

**Declared in:** [nixos/modules/services/misc/nzbget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbget.nix)

## `services.nzbget.settings`

NZBGet configuration, passed via command line using switch -o. Refer to <https://github.com/nzbgetcom/nzbget/blob/develop/nzbget.conf> for details on supported values.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MainDir = "/data";
}
```

**Declared in:** [nixos/modules/services/misc/nzbget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbget.nix)

## `services.nzbget.user`

User account under which NZBGet runs

**Type:** `string`

**Default:**

```nix
"nzbget"
```

**Declared in:** [nixos/modules/services/misc/nzbget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbget.nix)
