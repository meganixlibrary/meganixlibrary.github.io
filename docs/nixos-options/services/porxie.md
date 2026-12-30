---
title: "services.porxie"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.porxie"
license: "MIT"
options: 20
---

# services.porxie

## `services.porxie.enable`

Whether to enable Porxie, an ATProto blob proxy for secure content delivery.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.package`

The porxie package to use.

**Type:** `package`

**Default:**

```nix
pkgs.porxie
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.environmentFiles`

Files to load environment variables from. Use for secrets such as `PORXIE_SERVER_ADMIN_PASSWORD` and `PORXIE_POLICY_REQUEST_HEADERS`.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings`

Configuration for Porxie as environment variables. See the [README](https://codeberg.org/Blooym/porxie/src/branch/main/README.md) for detailed information about application configuration.

Secrets such as `settings.PORXIE_SERVER_ADMIN_PASSWORD` should be set via `environmentFiles` rather than here, as values set here will be readable in the Nix store.

**Type:** `open submodule of attribute set of (null or string or boolean or signed integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_BLOB_ALLOWED_MIMETYPES`

Blob mimetypes that can be served. Wildcards are supported "*/*", "image/\*", etc.

Validation is done loosely via content sniffing. Further validation can be done by a layer above this proxy, such as an image transformation service. When inference fails, the blob's type falls back to `application/octet-stream`. When that type is allowed, blobs failing inference can still be served.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_BLOB_CACHE_HEADER`

The Cache-Control header value to send alongside blob responses.

This does not affect internal cache lifetimes, only how downstream clients such as CDNs and browsers are instructed to cache responses.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_BLOB_HTTP_TIMEOUT`

Maximum duration before blob fetch requests are timed out.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_BLOB_MAX_SIZE`

Maximum blob size that can be served.

This value cannot be set higher than the system's total memory.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_BLOB_PROCESSING_TIMEOUT`

Maximum duration a blob can be processed by this server before aborting.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_CACHE_ALLOCATION`

Total memory allocation for the internal cache.

Blobs are cached using an LFU policy. The most frequently requested blobs are kept longest when the cache reaches maximum size.

For production deployments, a CDN or caching layer in front of this server is recommended for lower latency and better global availability.

The minimum value is 8mb and the maximum is the system's total memory.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_CACHE_BLOB_TTI`

How long blobs can be idle in the cache before expiring.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_CACHE_IDENTITY_TTL`

How long identity lookups (DID resolution, etc.) can be cached before expiring.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_CACHE_OWNERSHIP_TTL`

How long blob ownership can be cached before expiring.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_CACHE_POLICY_TTL`

How long policy decisions can be cached before expiring.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_IDENTITY_PLC_URL`

URL of the PLC instance used for `did:plc` lookups.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_POLICY_FAIL_OPEN`

Allow requests to proceed even if the policy service is unavailable.

Warning: enabling this means restricted blobs may be served when the policy service is unavailable.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_POLICY_REQUEST_HEADERS`

Headers sent alongside requests to the policy service.

Each header must be in the format `Name: value`.

As pipes are used as a delimiter, they cannot be contained in headers.

Should be set via `environmentFiles` for sensitive values such as API keys.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_POLICY_URL`

Policy service URL that DID+CID pairs will be checked against.

Requests are sent via XRPC to `<url>/xrpc/dev.blooym.porxie.getBlobPolicy`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_SERVER_ADDRESS`

Address to bind the server to.

Use the `ip:` prefix for an IP address (e.g. `ip:127.0.0.1:6314`), or on UNIX systems, the `unix:` prefix for a UNIX socket path (e.g. `unix:/run/porxie/porxie.sock`).

**Type:** `string`

**Default:**

```nix
"ip:127.0.0.1:6314"
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)

## `services.porxie.settings.PORXIE_SERVER_ADMIN_PASSWORD`

Admin password for authenticating privileged requests.

Authenticated requests always expect the username `admin` as per specification.

When not set, authenticated endpoints will be unavailable.

Should be set via `environmentFiles` rather than directly.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/porxie.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/porxie.nix)
