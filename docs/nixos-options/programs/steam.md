---
title: "programs.steam"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.steam"
license: "MIT"
options: 16
---

# programs.steam

## `programs.steam.enable`

Whether to enable steam.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.package`

The Steam package to use. Additional libraries are added from the system configuration to ensure graphics work properly.

Use this option to customise the Steam package rather than adding your custom Steam to [`environment.systemPackages`](../environment.md#environmentsystempackages) yourself.

**Type:** `package`

**Default:**

```nix
pkgs.steam
```

**Example:**

```nix
pkgs.steam.override {
  extraEnv = {
    MANGOHUD = true;
    OBS_VKCAPTURE = true;
    RADV_TEX_ANISO = 16;
  };
  extraLibraries = p: with p; [
    atk
  ];
}
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.dedicatedServer.openFirewall`

Open ports in the firewall for Source Dedicated Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.extest.enable`

Whether to enable Load the extest library into Steam, to translate X11 input events to uinput events (e.g. for using Steam Input on Wayland) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.extraCompatPackages`

Extra packages to be used as compatibility tools for Steam on Linux. Packages will be included in the `STEAM_EXTRA_COMPAT_TOOLS_PATHS` environmental variable. For more information see https://github.com/ValveSoftware/steam-for-linux/issues/6310.

These packages must be Steam compatibility tools that have a `steamcompattool` output.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  proton-ge-bin
]
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.extraPackages`

Additional packages to add to the Steam environment.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  gamescope
]
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.fontPackages`

Font packages to use in Steam.

Defaults to system fonts, but could be overridden to use other fonts — useful for users who would like to customize CJK fonts used in Steam. According to the [upstream issue](https://github.com/ValveSoftware/steam-for-linux/issues/10422#issuecomment-1944396010), Steam only follows the per-user fontconfig configuration.

**Type:** `list of package`

**Default:**

```nix
builtins.filter lib.types.package.check config.fonts.packages
```

**Example:**

```nix
with pkgs; [ source-han-sans ]
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.gamescopeSession`

Run a GameScope driven Steam session from your display-manager

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.gamescopeSession.enable`

Whether to enable GameScope Session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.gamescopeSession.args`

Arguments to be passed to GameScope for the session.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.gamescopeSession.env`

Environmental variables to be passed to GameScope for the session.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.gamescopeSession.steamArgs`

Arguments to be passed to Steam for the session.

**Type:** `list of string`

**Default:**

```nix
[
  "-tenfoot"
  "-pipewire-dmabuf"
]
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.localNetworkGameTransfers.openFirewall`

Open ports in the firewall for Steam Local Network Game Transfers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.protontricks.enable`

Whether to enable protontricks, a simple wrapper for running Winetricks commands for Proton-enabled games.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.protontricks.package`

The protontricks package to use.

**Type:** `package`

**Default:**

```nix
pkgs.protontricks
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)

## `programs.steam.remotePlay.openFirewall`

Open ports in the firewall for Steam Remote Play.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/steam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/steam.nix)
