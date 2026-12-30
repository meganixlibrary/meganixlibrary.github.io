---
title: "services.cfdyndns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cfdyndns"
license: "MIT"
options: 5
---

# services.cfdyndns

## `services.cfdyndns.enable`

Whether to enable Cloudflare Dynamic DNS Client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/cfdyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cfdyndns.nix)

## `services.cfdyndns.apiTokenFile`

The path to a file containing the API Token used to authenticate with CloudFlare.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/cfdyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cfdyndns.nix)

## `services.cfdyndns.apikeyFile`

The path to a file containing the API Key used to authenticate with CloudFlare.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/cfdyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cfdyndns.nix)

## `services.cfdyndns.email`

The email address to use to authenticate to CloudFlare.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/cfdyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cfdyndns.nix)

## `services.cfdyndns.records`

The records to update in CloudFlare.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "host.tld"
]
```

**Declared in:** [nixos/modules/services/misc/cfdyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cfdyndns.nix)
