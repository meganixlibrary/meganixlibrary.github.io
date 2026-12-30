---
title: "services.cloudflare-ddns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cloudflare-ddns"
license: "MIT"
options: 24
---

# services.cloudflare-ddns

## `services.cloudflare-ddns.enable`

Whether to enable Cloudflare Dynamic DNS service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.package`

The cloudflare-ddns package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cloudflare-ddns
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.cacheExpiration`

Duration for which API responses (like Zone ID, Record IDs) are cached. Uses Go's duration format (e.g., "6h", "1h30m").

**Type:** `string`

**Default:**

```nix
"6h"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.credentialsFile`

Path to a file containing the Cloudflare API authentication token. The file content should be in the format `CLOUDFLARE_API_TOKEN=YOUR_SECRET_TOKEN`. The service user needs read access to this file. Ensure permissions are secure (e.g., `0400` or `0440`) and ownership is appropriate Using `CLOUDFLARE_API_TOKEN` is preferred over the deprecated `CF_API_TOKEN`.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/cloudflare-ddns-token"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.deleteOnStop`

Whether to delete the managed DNS records and clear WAF lists when the service is stopped gracefully. Warning: Setting this to true with `updateCron = "@once"` will cause immediate deletion.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.detectionTimeout`

Timeout for detecting the public IP address.

**Type:** `string`

**Default:**

```nix
"5s"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.domains`

List of domain names (FQDNs) to manage. Wildcards like `*.example.com` are supported. These domains will be managed for both IPv4 and IPv6 unless overridden by `ip4Domains` or `ip6Domains`, or if the respective providers are disabled. This corresponds to the `DOMAINS` environment variable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "home.example.com"
  "*.dynamic.example.org"
]
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.group`

Group under which the service runs.

**Type:** `string`

**Default:**

```nix
"cloudflare-ddns"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.healthchecks`

URL for Healthchecks.io monitoring endpoint (optional).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://hc-ping.com/your-uuid"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.ip4Domains`

Explicit list of domains to manage only for IPv4. If set, overrides `domains` for IPv4. Corresponds to the `IP4_DOMAINS` environment variable.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "ipv4.example.com"
]
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.ip6Domains`

Explicit list of domains to manage only for IPv6. If set, overrides `domains` for IPv6. Corresponds to the `IP6_DOMAINS` environment variable.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "ipv6.example.com"
]
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.provider.ipv4`

IP detection provider for IPv4. Common values: `cloudflare.trace`, `cloudflare.doh`, `local`, `url:URL`, `none`. Use `none` to disable IPv4 updates. See cloudflare-ddns documentation for all options.

**Type:** `string`

**Default:**

```nix
"cloudflare.trace"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.provider.ipv6`

IP detection provider for IPv6. Common values: `cloudflare.trace`, `cloudflare.doh`, `local`, `url:URL`, `none`. Use `none` to disable IPv6 updates. See cloudflare-ddns documentation for all options.

**Type:** `string`

**Default:**

```nix
"cloudflare.trace"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.proxied`

Whether the managed DNS records should be proxied through Cloudflare ('orange cloud'). Accepts boolean values (`true`, `false`) or a domain expression. See cloudflare-ddns documentation for expression syntax (e.g., "is(a.com) \|\| sub(b.org)").

**Type:** `string`

**Default:**

```nix
"false"
```

**Example:**

```nix
"true"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.recordComment`

Comment to add to managed DNS records.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.shoutrrr`

List of Shoutrrr notification service URLs (optional).

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "discord://token@id"
  "gotify://host/token"
]
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.ttl`

Time To Live (TTL) for the DNS records in seconds. Must be 1 (for automatic) or between 30 and 86400.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.updateCron`

Cron expression for how often to check and update IPs. Use "@once" to run only once and then exit.

**Type:** `string`

**Default:**

```nix
"@every 5m"
```

**Example:**

```nix
"@hourly"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.updateOnStart`

Whether to perform an update check immediately on service start.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.updateTimeout`

Timeout for updating records via the Cloudflare API.

**Type:** `string`

**Default:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.uptimeKuma`

URL for Uptime Kuma push monitor endpoint (optional).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://status.example.com/api/push/tag?status=up&msg=OK&ping="
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.user`

User account under which the service runs.

**Type:** `string`

**Default:**

```nix
"cloudflare-ddns"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.wafListDescription`

Description for managed WAF lists (used when creating or verifying lists).

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)

## `services.cloudflare-ddns.wafLists`

List of WAF IP Lists to manage, in the format `account-id/list-name`. (Experimental feature as of cloudflare-ddns 1.14.0).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "YOUR_ACCOUNT_ID/allowed_dynamic_ips"
]
```

**Declared in:** [nixos/modules/services/networking/cloudflare-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-ddns.nix)
