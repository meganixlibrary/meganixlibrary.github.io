---
title: "services.duckdns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.duckdns"
license: "MIT"
options: 4
---

# services.duckdns

## `services.duckdns.enable`

Whether to enable DuckDNS Dynamic DNS Client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/duckdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/duckdns.nix)

## `services.duckdns.domains`

The domain(s) to update in DuckDNS (without the .duckdns.org suffix)

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "examplehost"
]
```

**Declared in:** [nixos/modules/services/misc/duckdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/duckdns.nix)

## `services.duckdns.domainsFile`

The path to a file containing a newline-separated list of DuckDNS domain(s) to be updated (without the .duckdns.org suffix)

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.writeText "duckdns-domains.txt" ''
  examplehost
  examplehost2
  examplehost3
''
```

**Declared in:** [nixos/modules/services/misc/duckdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/duckdns.nix)

## `services.duckdns.tokenFile`

The path to a file containing the token used to authenticate with DuckDNS.

**Type:** `absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/duckdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/duckdns.nix)
