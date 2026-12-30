---
title: "services.woodpecker-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.woodpecker-server"
license: "MIT"
options: 4
---

# services.woodpecker-server

## `services.woodpecker-server.enable`

Whether to enable the Woodpecker-Server, a CI/CD application for automatic builds, deployments and tests.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/woodpecker/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/woodpecker/server.nix)

## `services.woodpecker-server.package`

The woodpecker-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.woodpecker-server
```

**Declared in:** [nixos/modules/services/continuous-integration/woodpecker/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/woodpecker/server.nix)

## `services.woodpecker-server.environment`

woodpecker-server config environment variables, for other options read the [documentation](https://woodpecker-ci.org/docs/administration/configuration/server)

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  WOODPECKER_HOST = "https://woodpecker.example.com";
  WOODPECKER_OPEN = "true";
  WOODPECKER_GITEA = "true";
  WOODPECKER_GITEA_CLIENT = "ffffffff-ffff-ffff-ffff-ffffffffffff";
  WOODPECKER_GITEA_URL = "https://git.example.com";
}
```

**Declared in:** [nixos/modules/services/continuous-integration/woodpecker/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/woodpecker/server.nix)

## `services.woodpecker-server.environmentFile`

File to load environment variables from. This is helpful for specifying secrets. Example content of environmentFile:

```
WOODPECKER_AGENT_SECRET=your-shared-secret-goes-here
WOODPECKER_GITEA_SECRET=gto_**************************************
```

**Type:** `(list of absolute path) or absolute path convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/root/woodpecker-server.env"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/woodpecker/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/woodpecker/server.nix)
