---
title: "services.deluge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.deluge"
license: "MIT"
options: 14
---

# services.deluge

## `services.deluge.enable`

Whether to enable Deluge daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.package`

The deluge-2_x package to use.

**Type:** `package`

**Default:**

```nix
pkgs.deluge-2_x
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.authFile`

The file managing the authentication for deluge, the format of this file is straightforward, each line contains a username:password:level tuple in plaintext. It only has an effect when [`services.deluge.declarative`](#servicesdelugedeclarative) is set to `true`. See <https://dev.deluge-torrent.org/wiki/UserGuide/Authentication> for more information.

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/deluge-auth"
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.config`

Deluge core configuration for the core.conf file. Only has an effect when [`services.deluge.declarative`](#servicesdelugedeclarative) is set to `true`. String values must be quoted, integer and boolean values must not. See <https://git.deluge-torrent.org/deluge/tree/deluge/core/preferencesmanager.py#n41> for the available options.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  download_location = "/srv/torrents/";
  max_upload_speed = "1000.0";
  share_ratio_limit = "2.0";
  allow_remote = true;
  daemon_port = 58846;
  listen_ports = [ 6881 6889 ];
}
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.dataDir`

The directory where deluge will create files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/deluge"
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.declarative`

Whether to use a declarative deluge configuration. Only if set to `true`, the options [`services.deluge.config`](#servicesdelugeconfig), [`services.deluge.openFirewall`](#servicesdelugeopenfirewall) and [`services.deluge.authFile`](#servicesdelugeauthfile) will be applied.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.extraPackages`

Extra packages available at runtime to enable Deluge's plugins. For example, extraction utilities are required for the built-in "Extractor" plugin. This always contains unzip, gnutar, xz and bzip2.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.group`

Group under which deluge runs.

**Type:** `string`

**Default:**

```nix
"deluge"
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.openFilesLimit`

Number of files to allow deluged to open.

**Type:** `signed integer or string`

**Default:**

```nix
4096
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.openFirewall`

Whether to open the firewall for the ports in `services.deluge.config.listen_ports`. It only takes effet if [`services.deluge.declarative`](#servicesdelugedeclarative) is set to `true`.

It does NOT apply to the daemon port nor the web UI port. To access those ports securely check the documentation <https://dev.deluge-torrent.org/wiki/UserGuide/ThinClient#CreateSSHTunnel> or use a VPN or configure certificates for deluge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.user`

User account under which deluge runs.

**Type:** `string`

**Default:**

```nix
"deluge"
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.web.enable`

Whether to enable Deluge Web daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.web.openFirewall`

Open ports in the firewall for deluge web daemon

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)

## `services.deluge.web.port`

Deluge web UI port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8112
```

**Declared in:** [nixos/modules/services/torrent/deluge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/deluge.nix)
