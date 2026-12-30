---
title: "programs.unifi-endpoint"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.unifi-endpoint"
license: "MIT"
options: 2
---

# programs.unifi-endpoint

## `programs.unifi-endpoint.enable`

Whether to enable UniFi Endpoint, Ubiquiti's UniFi Identity VPN and WiFi client.

Installing a workspace CA certificate from the app does not work on NixOS: the app calls `update-ca-certificates` or `update-ca-trust`, and neither exists here. Add the certificate to the system trust store through your configuration instead:

```nix
security.pki.certificateFiles = [ ./workspace-ca.crt ];
```

WiFi and wired 802.1X authentication from the app need [`networking.networkmanager.enable`](../networking/networkmanager.md#networkingnetworkmanagerenable).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/unifi-endpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/unifi-endpoint.nix)

## `programs.unifi-endpoint.package`

The unifi-endpoint package to use.

**Type:** `package`

**Default:**

```nix
pkgs.unifi-endpoint
```

**Declared in:** [nixos/modules/programs/unifi-endpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/unifi-endpoint.nix)
