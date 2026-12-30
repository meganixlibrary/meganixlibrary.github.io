---
title: "services.bifrost"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bifrost"
license: "MIT"
options: 12
---

# services.bifrost

## `services.bifrost.enable`

Whether to enable Bifrost, a high-performance LLM gateway with native MCP support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.package`

The bifrost package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bifrost
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.environment`

Extra environment variables for the Bifrost service.

These end up world-readable in the Nix store, so pass provider API keys through [`services.bifrost.environmentFile`](#servicesbifrostenvironmentfile) instead.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BIFROST_ENV_LABEL = "prod";
}
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.environmentFile`

Environment file passed to the systemd service. Useful for passing provider API keys without making them world-readable in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/bifrost.env"
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.extraArgs`

Extra CLI arguments passed to `bifrost-http`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-some-flag"
  "value"
]
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.host`

Address Bifrost listens on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.logLevel`

Logger verbosity.

**Type:** `one of "debug", "info", "warn", "error"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.logStyle`

Logger output style.

**Type:** `one of "json", "pretty"`

**Default:**

```nix
"json"
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.openFirewall`

Open [`services.bifrost.port`](#servicesbifrostport) in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.port`

Port Bifrost listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
11111
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.settings`

Optional content for `config.json` under [`services.bifrost.stateDir`](#servicesbifroststatedir).

When set, the file is written on service start, overwriting any existing `config.json`. When `null`, Bifrost uses an existing `config.json` or bootstraps from environment variables / the admin UI.

This ends up world-readable in the Nix store, so keep secrets out of it: provider keys accept an `env.VARIABLE` reference, and the `postgres` backends of `config_store` and `logs_store` accept a `password_command` (an executable printing the password on stdout) instead of `password`.

**Type:** `null or JSON value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  providers = [
    {
      enabled = true;
      keys = [
        {
          name = "default";
          value = "env.OPENAI_API_KEY";
        }
      ];
      name = "openai";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)

## `services.bifrost.stateDir`

Application data directory (contains `config.json` and logs). Must be a direct child of `/var/lib` so it works with systemd's `StateDirectory=` and `DynamicUser=`.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/bifrost"
```

**Example:**

```nix
"/var/lib/bifrost"
```

**Declared in:** [nixos/modules/services/misc/bifrost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bifrost.nix)
