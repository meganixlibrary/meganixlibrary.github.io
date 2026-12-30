---
title: "services.qui"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.qui"
license: "MIT"
options: 9
---

# services.qui

## `services.qui.enable`

Whether to enable qui.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)

## `services.qui.package`

The qui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.qui
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)

## `services.qui.group`

Group to run qui as.

**Type:** `string`

**Default:**

```nix
"qui"
```

**Example:**

```nix
"torrents"
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)

## `services.qui.openFirewall`

Whether or not to open ports in the firewall for qui.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)

## `services.qui.secretFile`

Path to a file that contains the session secret. The session secret can be generated with `openssl rand -hex 32`.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/qui-session.txt"
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)

## `services.qui.settings`

qui configuration options.

Refer to the [template config](https://github.com/autobrr/qui/blob/main/internal/config/config.go) in the source code for the available options. The documentation contains the available [environment variables](https://getqui.com/docs/configuration/environment/), this can be used to get an overview.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  logLevel = "DEBUG";
  metricsEnabled = true;
  port = 7777;
}
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)

## `services.qui.settings.host`

The host address qui listens on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)

## `services.qui.settings.port`

The port qui listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7476
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)

## `services.qui.user`

User to run qui as.

**Type:** `string`

**Default:**

```nix
"qui"
```

**Declared in:** [nixos/modules/services/torrent/qui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qui.nix)
