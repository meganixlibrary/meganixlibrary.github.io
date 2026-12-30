---
title: "services.ddns-updater"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ddns-updater"
license: "MIT"
options: 3
---

# services.ddns-updater

## `services.ddns-updater.enable`

Whether to enable Container to update DNS records periodically with WebUI for many DNS providers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ddns-updater.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddns-updater.nix)

## `services.ddns-updater.package`

The ddns-updater package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ddns-updater
```

**Declared in:** [nixos/modules/services/networking/ddns-updater.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddns-updater.nix)

## `services.ddns-updater.environment`

Environment variables to be set for the ddns-updater service. DATADIR is ignored to enable using systemd DynamicUser. For full list see <https://github.com/qdm12/ddns-updater>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/ddns-updater.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddns-updater.nix)
