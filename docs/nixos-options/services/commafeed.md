---
title: "services.commafeed"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.commafeed"
license: "MIT"
options: 7
---

# services.commafeed

## `services.commafeed.enable`

Whether to enable CommaFeed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/commafeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/commafeed.nix)

## `services.commafeed.package`

The commafeed package to use.

**Type:** `package`

**Default:**

```nix
pkgs.commafeed
```

**Declared in:** [nixos/modules/services/web-apps/commafeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/commafeed.nix)

## `services.commafeed.environment`

Extra environment variables passed to CommaFeed, refer to <https://github.com/Athou/commafeed/blob/master/commafeed-server/config.yml.example> for supported values. The default user is `admin` and the default password is `admin`. Correct configuration for H2 database is already provided.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CF_SERVER_APPLICATIONCONNECTORS_0_PORT = 9090;
  CF_SERVER_APPLICATIONCONNECTORS_0_TYPE = "http";
}
```

**Declared in:** [nixos/modules/services/web-apps/commafeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/commafeed.nix)

## `services.commafeed.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/commafeed/commafeed.env"
```

**Declared in:** [nixos/modules/services/web-apps/commafeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/commafeed.nix)

## `services.commafeed.group`

Group under which CommaFeed runs.

**Type:** `string`

**Default:**

```nix
"commafeed"
```

**Declared in:** [nixos/modules/services/web-apps/commafeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/commafeed.nix)

## `services.commafeed.stateDir`

Directory holding all state for CommaFeed to run.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/commafeed"
```

**Declared in:** [nixos/modules/services/web-apps/commafeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/commafeed.nix)

## `services.commafeed.user`

User under which CommaFeed runs.

**Type:** `string`

**Default:**

```nix
"commafeed"
```

**Declared in:** [nixos/modules/services/web-apps/commafeed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/commafeed.nix)
