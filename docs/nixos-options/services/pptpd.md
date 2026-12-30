---
title: "services.pptpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pptpd"
license: "MIT"
options: 6
---

# services.pptpd

## `services.pptpd.enable`

Whether to enable pptpd, the Point-to-Point Tunneling Protocol daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pptpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pptpd.nix)

## `services.pptpd.clientIpRange`

The range from which client IPs are drawn.

**Type:** `string`

**Default:**

```nix
"10.124.124.2-11"
```

**Declared in:** [nixos/modules/services/networking/pptpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pptpd.nix)

## `services.pptpd.extraPppdOptions`

Adds extra lines to the pppd options file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  ms-dns 8.8.8.8
  ms-dns 8.8.4.4
''
```

**Declared in:** [nixos/modules/services/networking/pptpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pptpd.nix)

## `services.pptpd.extraPptpdOptions`

Adds extra lines to the pptpd configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/pptpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pptpd.nix)

## `services.pptpd.maxClients`

The maximum number of simultaneous connections.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/networking/pptpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pptpd.nix)

## `services.pptpd.serverIp`

The server-side IP address.

**Type:** `string`

**Default:**

```nix
"10.124.124.1"
```

**Declared in:** [nixos/modules/services/networking/pptpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pptpd.nix)
