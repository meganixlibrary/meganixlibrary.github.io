---
title: "services.gns3-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gns3-server"
license: "MIT"
options: 17
---

# services.gns3-server

## `services.gns3-server.enable`

Whether to enable GNS3 Server daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.package`

The gns3-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gns3-server
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.auth.enable`

Whether to enable password based HTTP authentication to access the GNS3 Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.auth.passwordFile`

A file containing the password to access the GNS3 Server.

> **Warning:** This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/gns3-server-password"
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.auth.user`

Username used to access the GNS3 Server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"gns3"
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.dynamips.enable`

Whether to enable Dynamips support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.dynamips.package`

The dynamips package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dynamips
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.log.debug`

Whether to enable debug logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.log.file`

Path of the file GNS3 Server should log to.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/log/gns3/server.log"
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.settings`

The global options in `config` file in ini format.

Refer to <https://docs.gns3.com/docs/using-gns3/administration/gns3-server-configuration-file/> for all available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  host = "127.0.0.1";
  port = 3080;
}
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.ssl.enable`

Whether to enable SSL encryption.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.ssl.certFile`

Path to the SSL certificate file. This certificate will be offered to, and may be verified by, clients.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/gns3/ssl/server.pem"
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.ssl.keyFile`

Private key file for the certificate.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/gns3/ssl/server.key"
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.ubridge.enable`

Whether to enable uBridge support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.ubridge.package`

The ubridge package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ubridge
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.vpcs.enable`

Whether to enable VPCS support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)

## `services.gns3-server.vpcs.package`

The vpcs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vpcs
```

**Declared in:** [nixos/modules/services/networking/gns3-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gns3-server.nix)
