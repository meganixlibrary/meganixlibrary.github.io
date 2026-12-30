---
title: "services.galene"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.galene"
license: "MIT"
options: 15
---

# services.galene

## `services.galene.enable`

Whether to enable Galene Service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.package`

The galene package to use.

**Type:** `package`

**Default:**

```nix
pkgs.galene
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.certFile`

Path to the server's certificate. The file is copied at runtime to Galene's data directory where it needs to reside.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/your/cert.pem"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.dataDir`

Data directory.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.galene.stateDir}/data"
```

**Example:**

```nix
"/var/lib/galene/data"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.group`

Group under which galene runs.

**Type:** `string`

**Default:**

```nix
"galene"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.groupsDir`

Web server directory.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.galene.stateDir}/groups"
```

**Example:**

```nix
"/var/lib/galene/groups"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.httpAddress`

HTTP listen address for galene.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.httpPort`

HTTP listen port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8443
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.insecure`

Whether Galene should listen in http or in https. If left as the default value (false), Galene needs to be fed a private key and a certificate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.keyFile`

Path to the server's private key. The file is copied at runtime to Galene's data directory where it needs to reside.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/your/key.pem"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.recordingsDir`

Recordings directory.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.galene.stateDir}/recordings"
```

**Example:**

```nix
"/var/lib/galene/recordings"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.stateDir`

The directory where Galene stores its internal state. If left as the default value this directory will automatically be created before the Galene server starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/galene"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.staticDir`

Web server directory.

**Type:** `absolute path`

**Default:**

```nix
"${package.static}/static"
```

**Example:**

```nix
"/var/lib/galene/static"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.turnAddress`

Built-in TURN server listen address and port. Set to "" to disable.

**Type:** `string`

**Default:**

```nix
"auto"
```

**Example:**

```nix
"127.0.0.1:1194"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)

## `services.galene.user`

User account under which galene runs.

**Type:** `string`

**Default:**

```nix
"galene"
```

**Declared in:** [nixos/modules/services/web-apps/galene.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/galene.nix)
