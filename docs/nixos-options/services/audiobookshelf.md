---
title: "services.audiobookshelf"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.audiobookshelf"
license: "MIT"
options: 8
---

# services.audiobookshelf

## `services.audiobookshelf.enable`

Whether to enable Audiobookshelf, self-hosted audiobook and podcast server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/audiobookshelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/audiobookshelf.nix)

## `services.audiobookshelf.package`

The audiobookshelf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.audiobookshelf
```

**Declared in:** [nixos/modules/services/web-apps/audiobookshelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/audiobookshelf.nix)

## `services.audiobookshelf.dataDir`

Path to Audiobookshelf config and metadata inside of /var/lib.

**Type:** `string`

**Default:**

```nix
"audiobookshelf"
```

**Declared in:** [nixos/modules/services/web-apps/audiobookshelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/audiobookshelf.nix)

## `services.audiobookshelf.group`

Group under which Audiobookshelf runs.

**Type:** `string`

**Default:**

```nix
"audiobookshelf"
```

**Declared in:** [nixos/modules/services/web-apps/audiobookshelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/audiobookshelf.nix)

## `services.audiobookshelf.host`

The host Audiobookshelf binds to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/audiobookshelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/audiobookshelf.nix)

## `services.audiobookshelf.openFirewall`

Open ports in the firewall for the Audiobookshelf web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/audiobookshelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/audiobookshelf.nix)

## `services.audiobookshelf.port`

The TCP port Audiobookshelf will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/web-apps/audiobookshelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/audiobookshelf.nix)

## `services.audiobookshelf.user`

User account under which Audiobookshelf runs.

**Type:** `string`

**Default:**

```nix
"audiobookshelf"
```

**Declared in:** [nixos/modules/services/web-apps/audiobookshelf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/audiobookshelf.nix)
