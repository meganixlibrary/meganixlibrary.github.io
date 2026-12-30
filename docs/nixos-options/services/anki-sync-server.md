---
title: "services.anki-sync-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.anki-sync-server"
license: "MIT"
options: 10
---

# services.anki-sync-server

## `services.anki-sync-server.enable`

Whether to enable anki-sync-server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.package`

The anki-sync-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.anki-sync-server
```

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.address`

IP address anki-sync-server listens to. Note host names are not resolved.

**Type:** `string`

**Default:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.baseDirectory`

Base directory where user(s) synchronized data will be stored.

**Type:** `string`

**Default:**

```nix
"%S/%N"
```

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.openFirewall`

Whether to open the firewall for the specified port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.port`

Port number anki-sync-server listens to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
27701
```

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.users`

List of user-password pairs to provide to the sync server.

**Type:** `list of (submodule)`

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.users.*.password`

Password accepted by anki-sync-server for the associated username. **WARNING**: This option is **not secure**. This password will be stored in *plaintext* and will be visible to *all users*. See `services.anki-sync-server.users.passwordFile` for a more secure option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.users.*.passwordFile`

File containing the password accepted by anki-sync-server for the associated username. Make sure to make readable only by root.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)

## `services.anki-sync-server.users.*.username`

User name accepted by anki-sync-server.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/anki-sync-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/anki-sync-server.nix)
