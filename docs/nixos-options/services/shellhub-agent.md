---
title: "services.shellhub-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.shellhub-agent"
license: "MIT"
options: 7
---

# services.shellhub-agent

## `services.shellhub-agent.enable`

Whether to enable ShellHub Agent daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/shellhub-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shellhub-agent.nix)

## `services.shellhub-agent.package`

The shellhub-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.shellhub-agent
```

**Declared in:** [nixos/modules/services/networking/shellhub-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shellhub-agent.nix)

## `services.shellhub-agent.keepAliveInterval`

Determine the interval to send the keep alive message to the server. This has a direct impact of the bandwidth used by the device.

**Type:** `signed integer`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/networking/shellhub-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shellhub-agent.nix)

## `services.shellhub-agent.preferredHostname`

Set the device preferred hostname. This provides a hint to the server to use this as hostname if it is available.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/shellhub-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shellhub-agent.nix)

## `services.shellhub-agent.privateKey`

Location where to store the ShellHub Agent private key.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/shellhub-agent/private.key"
```

**Declared in:** [nixos/modules/services/networking/shellhub-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shellhub-agent.nix)

## `services.shellhub-agent.server`

Server address of ShellHub Gateway to connect.

**Type:** `string`

**Default:**

```nix
"https://cloud.shellhub.io"
```

**Declared in:** [nixos/modules/services/networking/shellhub-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shellhub-agent.nix)

## `services.shellhub-agent.tenantId`

The tenant ID to use when connecting to the ShellHub Gateway.

**Type:** `string`

**Example:**

```nix
"ba0a880c-2ada-11eb-a35e-17266ef329d6"
```

**Declared in:** [nixos/modules/services/networking/shellhub-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shellhub-agent.nix)
