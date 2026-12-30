---
title: "services.xl2tpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xl2tpd"
license: "MIT"
options: 5
---

# services.xl2tpd

## `services.xl2tpd.enable`

Whether to enable xl2tpd, the Layer 2 Tunnelling Protocol Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/xl2tpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xl2tpd.nix)

## `services.xl2tpd.clientIpRange`

The range from which client IPs are drawn.

**Type:** `string`

**Default:**

```nix
"10.125.125.2-11"
```

**Declared in:** [nixos/modules/services/networking/xl2tpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xl2tpd.nix)

## `services.xl2tpd.extraPppdOptions`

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

**Declared in:** [nixos/modules/services/networking/xl2tpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xl2tpd.nix)

## `services.xl2tpd.extraXl2tpOptions`

Adds extra lines to the xl2tpd configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/xl2tpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xl2tpd.nix)

## `services.xl2tpd.serverIp`

The server-side IP address.

**Type:** `string`

**Default:**

```nix
"10.125.125.1"
```

**Declared in:** [nixos/modules/services/networking/xl2tpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xl2tpd.nix)
