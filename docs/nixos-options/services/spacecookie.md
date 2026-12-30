---
title: "services.spacecookie"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.spacecookie"
license: "MIT"
options: 12
---

# services.spacecookie

## `services.spacecookie.enable`

Whether to enable spacecookie.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.package`

The spacecookie package to use.

**Type:** `package`

**Default:**

```nix
pkgs.spacecookie
```

**Example:**

```nix
haskellPackages.spacecookie
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.address`

Address to listen on. Must be in the `ListenStream=` syntax of [`systemd.socket(5)`](https://www.freedesktop.org/software/systemd/man/systemd.socket.html).

**Type:** `string`

**Default:**

```nix
"[::]"
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.openFirewall`

Whether to open the necessary port in the firewall for spacecookie.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.port`

Port the gopher service should be exposed on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
70
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.settings`

Settings for spacecookie. The settings set here are directly translated to the spacecookie JSON config file. See [spacecookie.json(5)](https://sternenseemann.github.io/spacecookie/spacecookie.json.5.html) for explanations of all options.

**Type:** `open submodule of (JSON value)`

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.settings.hostname`

The hostname the service is reachable via. Clients will use this hostname for further requests after loading the initial gopher menu.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.settings.log.enable`

Whether to enable logging for spacecookie.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.settings.log.hide-ips`

If enabled, spacecookie will hide personal information of users like IP addresses from log output.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.settings.log.hide-time`

If enabled, spacecookie will not print timestamps at the beginning of every log line.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.settings.log.level`

Log level for the spacecookie service.

**Type:** `one of "info", "warn", "error"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)

## `services.spacecookie.settings.root`

The directory spacecookie should serve via gopher. Files in there need to be world-readable since the spacecookie service file sets `DynamicUser=true`.

**Type:** `absolute path`

**Default:**

```nix
"/srv/gopher"
```

**Declared in:** [nixos/modules/services/networking/spacecookie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/spacecookie.nix)
