---
title: "services.quassel"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.quassel"
license: "MIT"
options: 8
---

# services.quassel

## `services.quassel.enable`

Whether to enable the Quassel IRC client daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/quassel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quassel.nix)

## `services.quassel.package`

The quasselDaemon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.quasselDaemon
```

**Declared in:** [nixos/modules/services/networking/quassel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quassel.nix)

## `services.quassel.certificateFile`

Path to the certificate used for SSL connections with clients.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/quassel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quassel.nix)

## `services.quassel.dataDir`

The directory holding configuration files, the SQlite database and the SSL Cert.

**Type:** `string`

**Default:**

```nix
"/home/${config.services.quassel.user}/.config/quassel-irc.org"
```

**Declared in:** [nixos/modules/services/networking/quassel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quassel.nix)

## `services.quassel.interfaces`

The interfaces the Quassel daemon will be listening to. If `[ 127.0.0.1 ]`, only clients on the local host can connect to it; if `[ 0.0.0.0 ]`, clients can access it from any network interface.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/quassel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quassel.nix)

## `services.quassel.portNumber`

The port number the Quassel daemon will be listening to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4242
```

**Declared in:** [nixos/modules/services/networking/quassel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quassel.nix)

## `services.quassel.requireSSL`

Require SSL for connections from clients.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/quassel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quassel.nix)

## `services.quassel.user`

The existing user the Quassel daemon should run as. If left empty, a default "quassel" user will be created.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/quassel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quassel.nix)
