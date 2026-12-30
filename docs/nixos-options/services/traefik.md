---
title: "services.traefik"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.traefik"
license: "MIT"
options: 9
---

# services.traefik

## `services.traefik.enable`

Whether to enable Traefik web server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)

## `services.traefik.package`

The traefik package to use.

**Type:** `package`

**Default:**

```nix
pkgs.traefik
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)

## `services.traefik.dataDir`

Location for any persistent data traefik creates, ie. acme

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/traefik"
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)

## `services.traefik.dynamicConfigFile`

Path to traefik's dynamic configuration to use. (Using that option has precedence over `dynamicConfigOptions`)

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
/path/to/dynamic_config.toml
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)

## `services.traefik.dynamicConfigOptions`

Dynamic configuration for Traefik.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  http = {
    routers = {
      router1 = {
        rule = "Host(`localhost`)";
        service = "service1";
      };
    };
    services = {
      service1 = {
        loadBalancer = {
          servers = [
            {
              url = "http://localhost:8080";
            }
          ];
        };
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)

## `services.traefik.environmentFiles`

Files to load as environment file. Environment variables from this file will be substituted into the static configuration file using envsubst.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/traefik.env"
]
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)

## `services.traefik.group`

Set the group that traefik runs under. For the docker backend this needs to be set to `docker` instead.

**Type:** `string`

**Default:**

```nix
"traefik"
```

**Example:**

```nix
"docker"
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)

## `services.traefik.staticConfigFile`

Path to traefik's static configuration to use. (Using that option has precedence over `staticConfigOptions` and `dynamicConfigOptions`)

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
/path/to/static_config.toml
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)

## `services.traefik.staticConfigOptions`

Static configuration for Traefik.

**Type:** `TOML value`

**Default:**

```nix
{
  entryPoints = {
    http = {
      address = ":80";
    };
  };
}
```

**Example:**

```nix
{
  api = { };
  entryPoints = {
    http = {
      address = ":80";
    };
    web = {
      address = ":8080";
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-servers/traefik.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/traefik.nix)
