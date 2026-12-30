---
title: "services.iodine"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.iodine"
license: "MIT"
options: 10
---

# services.iodine

## `services.iodine.clients`

Each attribute of this option defines a systemd service that runs iodine. Many or none may be defined. The name of each service is `iodine-«name»` where «name» is the name of the corresponding attribute name.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foo = {
    server = "tunnel.mdomain.com";
    relay = "8.8.8.8";
    extraConfig = "-v";
  }
}
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.clients.<name>.extraConfig`

Additional command line parameters

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"-l 192.168.1.10 -p 23"
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.clients.<name>.passwordFile`

Path to a file containing the password.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.clients.<name>.relay`

DNS server to use as an intermediate relay to the iodined server

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"8.8.8.8"
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.clients.<name>.server`

Hostname of server running iodined

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"tunnel.mydomain.com"
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.server.enable`

enable iodined server

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.server.domain`

Domain or subdomain of which nameservers point to us

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"tunnel.mydomain.com"
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.server.extraConfig`

Additional command line parameters

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"-l 192.168.1.10 -p 23"
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.server.ip`

The assigned ip address or ip range

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"172.16.10.1/24"
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)

## `services.iodine.server.passwordFile`

File that contains password

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/iodine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iodine.nix)
