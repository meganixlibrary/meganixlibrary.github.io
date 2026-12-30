---
title: "services.hans"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hans"
license: "MIT"
options: 9
---

# services.hans

## `services.hans.clients`

Each attribute of this option defines a systemd service that runs hans. Many or none may be defined. The name of each service is `hans-«name»` where «name» is the name of the corresponding attribute name.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foo = {
    server = "192.0.2.1";
    extraConfig = "-v";
  }
}
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)

## `services.hans.clients.<name>.extraConfig`

Additional command line parameters

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"-v"
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)

## `services.hans.clients.<name>.passwordFile`

File that contains password

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)

## `services.hans.clients.<name>.server`

IP address of server running hans

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"192.0.2.1"
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)

## `services.hans.server.enable`

enable hans server

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)

## `services.hans.server.extraConfig`

Additional command line parameters

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"-v"
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)

## `services.hans.server.ip`

The assigned ip range

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"198.51.100.0"
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)

## `services.hans.server.passwordFile`

File that contains password

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)

## `services.hans.server.respondToSystemPings`

Force hans respond to ordinary pings

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/hans.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hans.nix)
