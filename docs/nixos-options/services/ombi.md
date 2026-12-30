---
title: "services.ombi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ombi"
license: "MIT"
options: 7
---

# services.ombi

## `services.ombi.enable`

Whether to enable Ombi, a web application that automatically gives your shared Plex or Emby users the ability to request content by themselves!

Optionally see <https://docs.ombi.app/info/reverse-proxy> on how to set up a reverse proxy .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/ombi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ombi.nix)

## `services.ombi.package`

The ombi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ombi
```

**Declared in:** [nixos/modules/services/misc/ombi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ombi.nix)

## `services.ombi.dataDir`

The directory where Ombi stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/ombi"
```

**Declared in:** [nixos/modules/services/misc/ombi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ombi.nix)

## `services.ombi.group`

Group under which Ombi runs.

**Type:** `string`

**Default:**

```nix
"ombi"
```

**Declared in:** [nixos/modules/services/misc/ombi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ombi.nix)

## `services.ombi.openFirewall`

Open ports in the firewall for the Ombi web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/ombi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ombi.nix)

## `services.ombi.port`

The port for the Ombi web interface.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/misc/ombi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ombi.nix)

## `services.ombi.user`

User account under which Ombi runs.

**Type:** `string`

**Default:**

```nix
"ombi"
```

**Declared in:** [nixos/modules/services/misc/ombi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ombi.nix)
