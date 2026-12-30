---
title: "services.wanderer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wanderer"
license: "MIT"
options: 21
---

# services.wanderer

## `services.wanderer.enable`

Whether to enable wanderer, a self-hosted trail database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.package`

The wanderer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wanderer
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.about`

Markdown shown in the "About" section to visitors who are not logged in. Note that changing this rebuilds the web frontend!

**Type:** `null or absolute path or string`

**Default:**

```nix
null
```

**Example:**

```nix
./about.md
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.host`

Address on which the wanderer web frontend listens.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.meilisearch.enable`

Whether to enable a local meilisearch instance through `services.meilisearch`. If disabled, point [`services.wanderer.settings.MEILI_URL`](#serviceswanderersettingsmeili_url) at an existing instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.openFirewall`

Whether to open [`services.wanderer.port`](#serviceswandererport) in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.plugins`

Plugins to install. The first-party plugins are available in `pkgs.wanderer.plugins`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.wanderer.plugins; [ komoot strava ]
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.pocketbase.host`

Address on which the wanderer PocketBase backend listens.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.pocketbase.port`

Port on which the wanderer PocketBase backend listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8090
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.port`

Port on which the wanderer web frontend listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.secrets`

Files containing secrets, passed to the backend as environment variables named after the attribute. `POCKETBASE_PROXY_SECRET` is passed to the frontend as well. The files are loaded with systemd's `LoadCredential` and need not be readable by the service user.

**Type:** `open submodule of attribute set of (null or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  POCKETBASE_ENCRYPTION_KEY = "/run/secrets/wanderer-encryption-key";
  POCKETBASE_PROXY_SECRET = "/run/secrets/wanderer-proxy-secret";
  POCKETBASE_SMTP_PASSWORD = "/run/secrets/wanderer-smtp-password";
}
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.secrets.MEILI_MASTER_KEY`

File containing the meilisearch master key.

**Type:** `null or absolute path`

**Default:**

```nix
if config.services.wanderer.meilisearch.enable then config.services.meilisearch.masterKeyFile else null
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.secrets.POCKETBASE_ENCRYPTION_KEY`

File containing the key used to encrypt secrets in the database. Must be exactly 32 characters long, for example generated with `openssl rand -hex 16`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/wanderer-encryption-key"
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.secrets.POCKETBASE_PROXY_SECRET`

File containing the secret authenticating the frontend to the backend, for example generated with `openssl rand -hex 32`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/wanderer-proxy-secret"
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.settings`

Environment variables passed to the wanderer backend and frontend. See [the wanderer documentation](https://wanderer.to/run/environment-configuration/) for available options. Secrets must be set using [`services.wanderer.secrets`](#serviceswanderersecrets) instead.

**Type:** `open submodule of attribute set of (null or boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ORIGIN = "https://wanderer.example.com";
  POCKETBASE_SMTP_ENABLED = true;
  POCKETBASE_SMTP_SENDER_NAME = "wanderer";
  PUBLIC_DISABLE_SIGNUP = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.settings.BODY_SIZE_LIMIT`

Maximum allowed request body size, and therefore upload size, in bytes. The suffixes `K`, `M` and `G` are accepted, `Infinity` disables the limit.

**Type:** `string`

**Default:**

```nix
"Infinity"
```

**Example:**

```nix
"512M"
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.settings.MEILI_URL`

URL of the meilisearch instance, including scheme and port.

**Type:** `string`

**Default:**

```nix
"http://${config.services.meilisearch.listenAddress}:${toString config.services.meilisearch.listenPort}"
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.settings.ORIGIN`

Scheme and address via which the wanderer frontend is reachable. This must match what users enter into their browser's address bar *exactly*, otherwise wanderer shows a warning about mismatched hosts on every page. This also applies when running behind a reverse proxy.

**Type:** `string`

**Example:**

```nix
"https://wanderer.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.settings.PUBLIC_DISABLE_SIGNUP`

Whether to disable signups of new users.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.settings.PUBLIC_POCKETBASE_URL`

URL under which the frontend reaches the PocketBase backend.

**Type:** `string`

**Default:**

```nix
"http://${config.services.wanderer.pocketbase.host}:${toString config.services.wanderer.pocketbase.port}"
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)

## `services.wanderer.settings.PUBLIC_PRIVATE_INSTANCE`

Whether to block visitors without an account from viewing any content.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wanderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wanderer.nix)
