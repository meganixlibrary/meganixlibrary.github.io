---
title: "programs.ioquake3"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.ioquake3"
license: "MIT"
options: 4
---

# programs.ioquake3

## `programs.ioquake3.enable`

Whether to enable ioquake3, an enhanced, cross-platform, open source engine for id Software's Quake 3.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/ioquake3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ioquake3.nix)

## `programs.ioquake3.package`

The ioquake3 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ioquake3
```

**Declared in:** [nixos/modules/programs/ioquake3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ioquake3.nix)

## `programs.ioquake3.baseq3`

Path to the directory containing the baseq3 files (pak\*.pk3).

Defaults to the freely redistributable demo data (pak0) merged with the 1.32 point release files (pak1-pak8), so the game runs out of the box without owning a retail copy.

This value is passed directly as fs_basepath, so pak files are searched for in `${baseq3}/baseq3/`, e.g. a value of `/var/lib/quake3` expects `/var/lib/quake3/baseq3/pak0.pk3` and so on. To use a full retail install instead, point this at the directory containing its `baseq3` folder.

**Type:** `package or absolute path`

**Default:**

```nix
"Freely redistributable Quake 3 demo data (`pak0`) plus the 1.32 point release files (`pak1`-`pak8`), merged together."
```

**Example:**

```nix
"/var/lib/quake3"
```

**Declared in:** [nixos/modules/programs/ioquake3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ioquake3.nix)

## `programs.ioquake3.settings`

ioquake3 configuration, written out as a cfg file that is loaded on startup via `+exec`. Keys are cvar names, values are the cvar values.

See <https://ioquake3.org/help/players-guide/> for some available configuration options.

**Type:** `attribute set of (string or signed integer or floating point number or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  name = "Player";
  sensitivity = 5;
  r_fullscreen = true;
  cl_maxfps = 125;
}
```

**Declared in:** [nixos/modules/programs/ioquake3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ioquake3.nix)
