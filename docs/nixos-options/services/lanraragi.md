---
title: "services.lanraragi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lanraragi"
license: "MIT"
options: 7
---

# services.lanraragi

## `services.lanraragi.enable`

Whether to enable LANraragi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lanraragi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lanraragi.nix)

## `services.lanraragi.package`

The lanraragi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lanraragi
```

**Declared in:** [nixos/modules/services/web-apps/lanraragi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lanraragi.nix)

## `services.lanraragi.openFirewall`

Open ports in the firewall for LANraragi's web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lanraragi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lanraragi.nix)

## `services.lanraragi.passwordFile`

A file containing the password for LANraragi's admin interface.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/lanraragi-password"
```

**Declared in:** [nixos/modules/services/web-apps/lanraragi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lanraragi.nix)

## `services.lanraragi.port`

Port for LANraragi's web interface.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/lanraragi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lanraragi.nix)

## `services.lanraragi.redis.passwordFile`

A file containing the password for LANraragi's Redis server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/redis-lanraragi-password"
```

**Declared in:** [nixos/modules/services/web-apps/lanraragi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lanraragi.nix)

## `services.lanraragi.redis.port`

Port for LANraragi's Redis server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/web-apps/lanraragi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lanraragi.nix)
