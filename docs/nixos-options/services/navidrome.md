---
title: "services.navidrome"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.navidrome"
license: "MIT"
options: 14
---

# services.navidrome

## `services.navidrome.enable`

Whether to enable Navidrome music server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.package`

The navidrome package to use.

**Type:** `package`

**Default:**

```nix
pkgs.navidrome
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.environmentFile`

Environment file, used to set any secret ND\_\* environment variables.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.finalPackage`

The final navidrome package including all selected plugins.

**Type:** `package` (read only)

**Default:**

```nix
cfg.package.withPlugins cfg.withPlugins;
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.group`

Group under which Navidrome runs.

**Type:** `string`

**Default:**

```nix
"navidrome"
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.openFirewall`

Whether to open the TCP port in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.settings`

Configuration for Navidrome, see <https://www.navidrome.org/docs/usage/configuration-options/> for supported values.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MusicFolder = "/mnt/music";
}
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.settings.Address`

Address to run Navidrome on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.settings.EnableInsightsCollector`

Enable anonymous usage data collection, see <https://www.navidrome.org/docs/getting-started/insights/> for details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.settings.Plugins.Enabled`

Enable plugin support in navidrome.

**Type:** `unspecified value`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.settings.Plugins.Folder`

The folder containing navidrome plugins.

This directory is automatically created from plugins defined in `services.navidrome.plugins`.

**Type:** `string` (read only)

**Default:**

```nix
"${config.services.navidrome.finalPackage}/share/plugins"
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.settings.Port`

Port to run Navidrome on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4533
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.user`

User under which Navidrome runs.

**Type:** `string`

**Default:**

```nix
"navidrome"
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)

## `services.navidrome.withPlugins`

Plugins to bundle with Navidrome

**Type:** `function that evaluates to a(n) list of wasm plugins loaded by Navidrome`

**Default:**

```nix
<function>
```

**Example:**

```nix
p: [ p.listenbrainz-daily-playlist ];
```

**Declared in:** [nixos/modules/services/audio/navidrome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/navidrome.nix)
