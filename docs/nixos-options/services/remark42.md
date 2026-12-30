---
title: "services.remark42"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.remark42"
license: "MIT"
options: 10
---

# services.remark42

## `services.remark42.enable`

Whether to enable Remark42 commenting server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.package`

The remark42 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.remark42
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.dataDir`

Working directory for Remark42. Data files are stored here and automatic backups will be created in this directory by default.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/remark42"
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.environmentFile`

Optional environment file in systemd `EnvironmentFile=` format. Use this for secrets to avoid storing them in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/remark42.env"
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.listenAddress`

Bind address (`REMARK_ADDRESS`).

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.openFirewall`

Whether to open the firewall for `port`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.port`

Listen port (`REMARK_PORT`).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.remarkUrl`

Public URL of this Remark42 instance. This is passed to the backend as `REMARK_URL` and should match the frontend embed config `host`.

**Type:** `string`

**Example:**

```nix
"https://comments.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.settings`

Extra environment variables passed to Remark42.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  AUTH_ANON = "true";
}
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)

## `services.remark42.sites`

Site IDs served by this instance (passed as `SITE`, comma-separated). The frontend embed config `site_id` must match one of these values.

**Type:** `list of string`

**Default:**

```nix
[
  "remark"
]
```

**Example:**

```nix
[
  "blog"
  "docs"
]
```

**Declared in:** [nixos/modules/services/web-apps/remark42.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/remark42.nix)
