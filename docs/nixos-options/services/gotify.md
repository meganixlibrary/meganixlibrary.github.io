---
title: "services.gotify"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gotify"
license: "MIT"
options: 5
---

# services.gotify

## `services.gotify.enable`

Whether to enable Gotify webserver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/gotify-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotify-server.nix)

## `services.gotify.package`

The gotify-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gotify-server
```

**Declared in:** [nixos/modules/services/web-apps/gotify-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotify-server.nix)

## `services.gotify.environment`

Config environment variables for the gotify-server. See <https://gotify.net/docs/config> for more details.

**Type:** `attribute set of (string or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GOTIFY_DATABASE_DIALECT = "sqlite3";
  GOTIFY_SERVER_PORT = 8080;
}
```

**Declared in:** [nixos/modules/services/web-apps/gotify-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotify-server.nix)

## `services.gotify.environmentFiles`

Files containing additional config environment variables for gotify-server. Secrets should be set in environmentFiles instead of environment.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/gotify-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotify-server.nix)

## `services.gotify.stateDirectoryName`

The name of the directory below `/var/lib` where gotify stores its runtime data.

**Type:** `string`

**Default:**

```nix
"gotify-server"
```

**Declared in:** [nixos/modules/services/web-apps/gotify-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotify-server.nix)
