---
title: "services.quake3-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.quake3-server"
license: "MIT"
options: 7
---

# services.quake3-server

## `services.quake3-server.enable`

Whether to enable Quake 3 dedicated server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/quake3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/quake3-server.nix)

## `services.quake3-server.package`

The ioquake3 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ioquake3
```

**Declared in:** [nixos/modules/services/games/quake3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/quake3-server.nix)

## `services.quake3-server.baseq3`

Path to the baseq3 files (pak\*.pk3). If this is on the nix store (type = package) all .pk3 files should be saved in the top-level directory. If this is on another filesystem (e.g /var/lib/baseq3) the .pk3 files are searched in \$baseq3/.q3a/baseq3/

**Type:** `package or absolute path`

**Default:**

Manually downloaded Quake 3 installation directory.

**Example:**

```nix
"/var/lib/q3ds"
```

**Declared in:** [nixos/modules/services/games/quake3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/quake3-server.nix)

## `services.quake3-server.extraConfig`

Extra configuration lines appended after `settings`, for anything that isn't a plain persisted cvar: map-rotation scripts, `exec`, `vstr`, aliases, or cvars that need `set`/`sets`/`sett`/`setu` instead of `seta`. Note that options changed via RCON will not be persisted. To list all possible options, use "cvarlist 1" via RCON.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  // map rotation and other things that don't map onto plain cvars
  set d1 "map q3dm1 ; set nextmap vstr d2"
  set d2 "map q3dm7 ; set nextmap vstr d1"
  vstr d1
  
  // rarely needed: cvars with a non-seta flag
  sets sv_privatePassword "hidden"
''
```

**Declared in:** [nixos/modules/services/games/quake3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/quake3-server.nix)

## `services.quake3-server.openFirewall`

Open the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/quake3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/quake3-server.nix)

## `services.quake3-server.settings`

Quake 3 cvars set via `seta` on server start (i.e. persisted, archive-flagged cvars – the vast majority of server settings). Note that options changed via RCON will not be persisted. To list all possible options, use "cvarlist 1" via RCON.

**Type:** `open submodule of attribute set of (null or string or boolean or signed integer or floating point number or 16 bit unsigned integer; between 0 and 65535 (both inclusive))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  g_gametype = 0;
  sv_hostname = "My Quake 3 server";
  sv_pure = true;
}
```

**Declared in:** [nixos/modules/services/games/quake3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/quake3-server.nix)

## `services.quake3-server.settings.net_port`

UDP port for the dedicated server to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
27960
```

**Declared in:** [nixos/modules/services/games/quake3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/quake3-server.nix)
