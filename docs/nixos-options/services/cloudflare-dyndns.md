---
title: "services.cloudflare-dyndns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cloudflare-dyndns"
license: "MIT"
options: 9
---

# services.cloudflare-dyndns

## `services.cloudflare-dyndns.enable`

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

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)

## `services.cloudflare-dyndns.package`

The cloudflare-dyndns package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cloudflare-dyndns
```

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)

## `services.cloudflare-dyndns.apiTokenFile`

The path to a file containing the CloudFlare API token.

**Type:** `absolute path not in the Nix store`

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)

## `services.cloudflare-dyndns.deleteMissing`

Whether to delete the record when no IP address is found.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)

## `services.cloudflare-dyndns.domains`

List of domain names to update records for.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)

## `services.cloudflare-dyndns.frequency`

Run cloudflare-dyndns with the given frequency (see [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for the format). If null, do not run automatically.

**Type:** `null or string`

**Default:**

```nix
"*:0/5"
```

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)

## `services.cloudflare-dyndns.ipv4`

Whether to enable setting IPv4 A records.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)

## `services.cloudflare-dyndns.ipv6`

Whether to enable setting IPv6 AAAA records.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)

## `services.cloudflare-dyndns.proxied`

Whether this is a DNS-only record, or also being proxied through CloudFlare.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cloudflare-dyndns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cloudflare-dyndns.nix)
