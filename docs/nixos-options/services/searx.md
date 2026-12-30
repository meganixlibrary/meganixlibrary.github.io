---
title: "services.searx"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.searx"
license: "MIT"
options: 13
---

# services.searx

## `services.searx.enable`

Whether to enable Searx, the meta search engine.

**Type:** `boolean`

**Default:**

```nix
false
```

**Related packages:**

- [`pkgs.searx`](https://search.nixos.org/packages?show=searx&sort=relevance&query=searx)

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.package`

The searxng package to use.

**Type:** `package`

**Default:**

```nix
pkgs.searxng
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.configureNginx`

Whether to configure nginx as an frontend to uwsgi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.configureUwsgi`

Whether to run searx in uWSGI as a "vassal", instead of using its built-in HTTP server. This is the recommended mode for public or large instances, but is unnecessary for LAN or local-only use.

> **Warning:** The built-in HTTP server logs all queries by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.domain`

The domain under which searxng will be served. Right now this is only used with the configureNginx option.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.environmentFile`

Environment file (see [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) "EnvironmentFile=" section for the syntax) to define variables for Searx. This option can be used to safely include secret keys into the Searx configuration.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.faviconsSettings`

Favicons settings for SearXNG.

> **Note:** For available settings, see the SearXNG [schema file](https://github.com/searxng/searxng/blob/master/searx/favicons/favicons.toml).

**Type:** `attribute set of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  favicons = {
    cfg_schema = 1;
    cache = {
      db_url = "/var/cache/searx/faviconcache.db";
      HOLD_TIME = 5184000;
      LIMIT_TOTAL_BYTES = 2147483648;
      BLOB_MAX_BYTES = 40960;
      MAINTENANCE_MODE = "auto";
      MAINTENANCE_PERIOD = 600;
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.limiterSettings`

Limiter settings for SearXNG.

> **Note:** For available settings, see the SearXNG [schema file](https://github.com/searxng/searxng/blob/master/searx/limiter.toml).

**Type:** `attribute set of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  botdetection = {
    ipv4_prefix = 32;
    ipv6_prefix = 56;

    trusted_proxies = [
      "127.0.0.0/8"
      "::1"
    ];

    ip_lists.block_ip = [
      # "93.184.216.34" # example.org
    ];
  };
}
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.openFirewall`

Whether to open the port in the firewall. Enabling this option adds the port specified in `services.settings.server.port` to [`networking.firewall.allowedTCPPorts`](../networking/firewall.md#networkingfirewallallowedtcpports).

> **Note:** When this option is set to true, `services.settings.server.port` must be set as well or an error will be thrown.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.redisCreateLocally`

Configure a local Redis server for SearXNG. This is required if you want to enable the rate limiter and bot protection of SearXNG.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.settings`

Searx settings. These will be merged with (taking precedence over) the default configuration. It's also possible to refer to environment variables (defined in [`services.searx.environmentFile`](#servicessearxenvironmentfile)) using the syntax `$VARIABLE_NAME`.

> **Note:** For available settings, see the Searx [docs](https://docs.searxng.org/admin/settings/index.html).

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  server.port = 8080;
  server.bind_address = "0.0.0.0";
  server.secret_key = "$SEARX_SECRET_KEY";

  engines = [ {
    name = "wolframalpha";
    shortcut = "wa";
    api_key = "$WOLFRAM_API_KEY";
    engine = "wolframalpha_api";
  } ];
}
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.settingsPath`

The path of the SearXNG settings directory or the settings.yml file. If no path is specified, a default one is used (default config file has debug mode enabled).

> **Note:** Setting this options overrides [`services.searx.settings`](#servicessearxsettings).

> **Warning:** This path, along with any secret keys it contains, will be copied into the world-readable Nix store.

**Type:** `absolute path`

**Default:**

```nix
"/run/searx"
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)

## `services.searx.uwsgiConfig`

Additional configuration of the uWSGI vassal running searx. It should notably specify on which interfaces and ports the vassal should listen.

**Type:** `Json value or lambda`

**Default:**

```nix
{
  http = ":8080";
}
```

**Example:**

```nix
{
  disable-logging = true;
  http = ":8080";                   # serve via HTTP...
  socket = "/run/searx/searx.sock"; # ...or UNIX socket
  chmod-socket = "660";             # allow the searx group to read/write to the socket
}
```

**Declared in:** [nixos/modules/services/networking/searx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/searx.nix)
