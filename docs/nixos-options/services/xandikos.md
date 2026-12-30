---
title: "services.xandikos"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xandikos"
license: "MIT"
options: 9
---

# services.xandikos

## `services.xandikos.enable`

Whether to enable Xandikos CalDAV and CardDAV server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)

## `services.xandikos.package`

The xandikos package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xandikos
```

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)

## `services.xandikos.address`

The IP address on which Xandikos will listen. By default listens on localhost.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)

## `services.xandikos.extraOptions`

Extra command line arguments to pass to xandikos.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "--autocreate"
  "--defaults"
  "--current-user-principal user"
  "--dump-dav-xml"
]
```

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)

## `services.xandikos.nginx`

Configuration for nginx reverse proxy.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)

## `services.xandikos.nginx.enable`

Configure the nginx reverse proxy settings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)

## `services.xandikos.nginx.hostName`

The hostname use to setup the virtualhost configuration

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)

## `services.xandikos.port`

The port of the Xandikos web application

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)

## `services.xandikos.routePrefix`

Path to Xandikos. Useful when Xandikos is behind a reverse proxy.

**Type:** `string`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/services/networking/xandikos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xandikos.nix)
