---
title: "services.silverbullet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.silverbullet"
license: "MIT"
options: 10
---

# services.silverbullet

## `services.silverbullet.enable`

Whether to enable Silverbullet, an open-source, self-hosted, offline-capable Personal Knowledge Management (PKM) web application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.package`

The silverbullet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.silverbullet
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.envFile`

File containing extra environment variables. For example:

```
SB_USER=user:password
SB_AUTH_TOKEN=abcdefg12345
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/silverbullet.env"
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.extraArgs`

Extra arguments passed to silverbullet.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--single"
]
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.group`

The group to run Silverbullet under. By default, a group named `silverbullet` will be created.

**Type:** `string`

**Default:**

```nix
"silverbullet"
```

**Example:**

```nix
"yourGroup"
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.listenAddress`

Address or hostname to listen on. Defaults to 127.0.0.1.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.listenPort`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.openFirewall`

Open port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.spaceDir`

Folder to store Silverbullet's space/workspace. By default it is located at `/var/lib/silverbullet`.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/silverbullet"
```

**Example:**

```nix
"/home/yourUser/silverbullet"
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)

## `services.silverbullet.user`

The user to run Silverbullet as. By default, a user named `silverbullet` will be created whose space directory is [spaceDir](#servicessilverbulletspacedir).

**Type:** `string`

**Default:**

```nix
"silverbullet"
```

**Example:**

```nix
"yourUser"
```

**Declared in:** [nixos/modules/services/web-apps/silverbullet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/silverbullet.nix)
