---
title: "services.tautulli"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tautulli"
license: "MIT"
options: 8
---

# services.tautulli

## `services.tautulli.enable`

Whether to enable Tautulli Plex Monitor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tautulli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tautulli.nix)

## `services.tautulli.package`

The tautulli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tautulli
```

**Declared in:** [nixos/modules/services/misc/tautulli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tautulli.nix)

## `services.tautulli.configFile`

The location of Tautulli's config file.

**Type:** `string`

**Default:**

```nix
"/var/lib/plexpy/config.ini"
```

**Declared in:** [nixos/modules/services/misc/tautulli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tautulli.nix)

## `services.tautulli.dataDir`

The directory where Tautulli stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/plexpy"
```

**Declared in:** [nixos/modules/services/misc/tautulli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tautulli.nix)

## `services.tautulli.group`

Group under which Tautulli runs.

**Type:** `string`

**Default:**

```nix
"nogroup"
```

**Declared in:** [nixos/modules/services/misc/tautulli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tautulli.nix)

## `services.tautulli.openFirewall`

Open ports in the firewall for Tautulli.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tautulli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tautulli.nix)

## `services.tautulli.port`

TCP port where Tautulli listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8181
```

**Declared in:** [nixos/modules/services/misc/tautulli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tautulli.nix)

## `services.tautulli.user`

User account under which Tautulli runs.

**Type:** `string`

**Default:**

```nix
"plexpy"
```

**Declared in:** [nixos/modules/services/misc/tautulli.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tautulli.nix)
