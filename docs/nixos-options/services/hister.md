---
title: "services.hister"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hister"
license: "MIT"
options: 10
---

# services.hister

## `services.hister.enable`

Whether to enable Hister, a web history service with content-based search.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.package`

The hister package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hister
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.configPath`

Path to an existing Hister configuration file mounted read-only into the service runtime directory and passed via `HISTER_CONFIG`. Mutually exclusive with [`services.hister.settings`](#serviceshistersettings).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/hister/config.yml"
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.dataDir`

Directory where Hister stores its data. When `null` (the default), the service is isolated under `/var/lib/hister` via systemd's `StateDirectory=`. When set to an explicit path, that path is created with `systemd-tmpfiles` and granted via `ReadWritePaths=` instead.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/hister"
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.environmentFile`

Path to an environment file (read at service start) used to inject secrets such as `HISTER__APP__ACCESS_TOKEN` without placing them in the world-readable Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/hister.env"
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.group`

Group under which Hister runs.

**Type:** `string`

**Default:**

```nix
"hister"
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.openFirewall`

Whether to open [`services.hister.port`](#serviceshisterport) in the firewall. Has no effect if `port` is `null`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.port`

Port on which Hister listens. When set, this overrides the port in `server.address` from the configuration file via the `HISTER_PORT` environment variable.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
4433
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.settings`

Hister configuration rendered to YAML and passed via `HISTER_CONFIG`. Accepts any structure the server accepts: see the `app`, `server`, `indexer`, `crawler`, `hotkeys`, `extractors`, `semantic_search`, and `sensitive_content_patterns` blocks documented upstream.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  app = {
    search_url = "https://google.com/search?q={query}";
    log_level = "info";
  };
  server = {
    address = "127.0.0.1:4433";
    database = "db.sqlite3";
  };
  hotkeys.web = {
    "/" = "focus_search_input";
    "enter" = "open_result";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)

## `services.hister.user`

User account under which Hister runs.

**Type:** `string`

**Default:**

```nix
"hister"
```

**Declared in:** [nixos/modules/services/web-apps/hister.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hister.nix)
