---
title: "services.freshrss"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.freshrss"
license: "MIT"
options: 22
---

# services.freshrss

## `services.freshrss.enable`

Whether to enable FreshRSS RSS aggregator and reader with php-fpm backend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.package`

The freshrss package to use.

**Type:** `package`

**Default:**

```nix
pkgs.freshrss
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.api.enable`

Whether to enable API access for mobile apps and third-party clients (Google Reader API and Fever API). Users must set individual API passwords in their profile settings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.authType`

Authentication type for FreshRSS.

**Type:** `one of "form", "http_auth", "none"`

**Default:**

```nix
"form"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.baseUrl`

Default URL for FreshRSS.

**Type:** `string`

**Example:**

```nix
"https://freshrss.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.dataDir`

Default data folder for FreshRSS.

**Type:** `string`

**Default:**

```nix
"/var/lib/freshrss"
```

**Example:**

```nix
"/mnt/freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.database.host`

Database host for FreshRSS.

**Type:** `null or string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.database.name`

Database name for FreshRSS.

**Type:** `null or string`

**Default:**

```nix
"freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.database.passFile`

Database password file for FreshRSS.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.database.port`

Database port for FreshRSS.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.database.tableprefix`

Database table prefix for FreshRSS.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.database.type`

Database type.

**Type:** `one of "sqlite", "pgsql", "mysql"`

**Default:**

```nix
"sqlite"
```

**Example:**

```nix
"pgsql"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.database.user`

Database user for FreshRSS.

**Type:** `null or string`

**Default:**

```nix
"freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.defaultUser`

Default username for FreshRSS.

**Type:** `string`

**Default:**

```nix
"admin"
```

**Example:**

```nix
"eva"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.extensions`

Additional extensions to be used.

**Type:** `list of package`

**Default:**

```nix
[]
```

**Example:**

```nix
with freshrss-extensions; [
  youtube
] ++ [
  (freshrss-extensions.buildFreshRssExtension {
    FreshRssExtUniqueId = "ReadingTime";
    pname = "reading-time";
    version = "1.5";
    src = pkgs.fetchFromGitLab {
      domain = "framagit.org";
      owner = "Lapineige";
      repo = "FreshRSS_Extension-ReadingTime";
      rev = "fb6e9e944ef6c5299fa56ffddbe04c41e5a34ebf";
     hash = "sha256-C5cRfaphx4Qz2xg2z+v5qRji8WVSIpvzMbethTdSqsk=";
   };
  })
]
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.internalHostAllowlist`

Hosts on local and private networks that FreshRSS fetches feeds from.

FreshRSS blocks requests to local and private networks, such as `127.0.0.1`, by default. Each entry is a `host:port` pair, a network in CIDR notation (`0.0.0.0/0` for any IPv4, `::/0` for any IPv6 address) or `*` for all hosts (unsafe).

This list overrides the allowlist set in the web UI.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "rss-bridge.lan:80"
  "192.168.1.0/24"
  "127.0.0.1:8080"
]
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.language`

Default language for FreshRSS.

**Type:** `string`

**Default:**

```nix
"en"
```

**Example:**

```nix
"de"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.passwordFile`

Password for the defaultUser for FreshRSS.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.pool`

Name of the php-fpm pool to use and setup. If not specified, a pool will be created with default values.

**Type:** `null or string`

**Default:**

```nix
"freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.user`

User under which FreshRSS runs.

**Type:** `string`

**Default:**

```nix
"freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.virtualHost`

Name of the caddy/nginx virtualhost to use and setup.

**Type:** `string`

**Default:**

```nix
"freshrss"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)

## `services.freshrss.webserver`

Whether to use nginx or caddy for virtual host management.

Further nginx configuration can be done by adapting `services.nginx.virtualHosts.<name>`. See [`services.nginx.virtualHosts`](nginx/virtualHosts.md#servicesnginxvirtualhosts-1) for further information.

Further caddy configuration can be done by adapting `services.caddy.virtualHosts.<name>`. See [`services.caddy.virtualHosts`](caddy.md#servicescaddyvirtualhosts) for further information.

**Type:** `one of "nginx", "caddy"`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/web-apps/freshrss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freshrss.nix)
