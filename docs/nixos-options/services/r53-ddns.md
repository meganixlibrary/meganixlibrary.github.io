---
title: "services.r53-ddns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.r53-ddns"
license: "MIT"
options: 7
---

# services.r53-ddns

## `services.r53-ddns.enable`

Whether to enable r53-ddyns.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/r53-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/r53-ddns.nix)

## `services.r53-ddns.domain`

The name of your domain in Route53

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/r53-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/r53-ddns.nix)

## `services.r53-ddns.environmentFile`

File containing the AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY in the format of an EnvironmentFile as described by [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html)

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/r53-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/r53-ddns.nix)

## `services.r53-ddns.hostname`

Manually specify the hostname. Otherwise the tool will try to use the name returned by the OS (Call to gethostname)

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/r53-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/r53-ddns.nix)

## `services.r53-ddns.interval`

How often to update the entry

**Type:** `string`

**Default:**

```nix
"15min"
```

**Declared in:** [nixos/modules/services/networking/r53-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/r53-ddns.nix)

## `services.r53-ddns.ttl`

The TTL for the generated record

**Type:** `signed integer`

**Declared in:** [nixos/modules/services/networking/r53-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/r53-ddns.nix)

## `services.r53-ddns.zoneID`

The ID of your zone in Route53

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/r53-ddns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/r53-ddns.nix)
