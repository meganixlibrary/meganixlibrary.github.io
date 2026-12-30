---
title: "services.adguardhome"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.adguardhome"
license: "MIT"
options: 9
---

# services.adguardhome

## `services.adguardhome.enable`

Whether to enable AdGuard Home network-wide ad blocker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)

## `services.adguardhome.package`

The package that runs adguardhome.

**Type:** `package`

**Default:**

```nix
pkgs.adguardhome
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)

## `services.adguardhome.allowDHCP`

Allows AdGuard Home to open raw sockets (`CAP_NET_RAW`), which is required for the integrated DHCP server.

The default enables this conditionally if the declarative configuration enables the integrated DHCP server. Manually setting this option is only required for non-declarative setups.

**Type:** `boolean`

**Default:**

```nix
config.services.adguardhome.settings.dhcp.enabled or false
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)

## `services.adguardhome.extraArgs`

Extra command line parameters to be passed to the adguardhome binary.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)

## `services.adguardhome.mutableSettings`

Allow changes made on the AdGuard Home web interface to persist between service restarts.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)

## `services.adguardhome.openFirewall`

Open ports in the firewall for the AdGuard Home web interface. Does not open the port needed to access the DNS resolver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)

## `services.adguardhome.settings`

AdGuard Home configuration. Refer to <https://github.com/AdguardTeam/AdGuardHome/wiki/Configuration#configuration-file> for details on supported values.

> **Note:** On start and if `mutableSettings` is `true`, these options are merged into the configuration file on start, taking precedence over configuration changes made on the web interface.
>
> Set this to `null` (default) for a non-declarative configuration without any Nix-supplied values. Declarative configurations are supplied with a default `schema_version`, and `http.address`.

**Type:** `null or (open submodule of (YAML 1.1 value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)

## `services.adguardhome.settings.http.address`

Address to serve the web interface on, in the `host:port` format.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:3000"
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)

## `services.adguardhome.settings.schema_version`

Schema version for the configuration. Defaults to the `schema_version` supplied by `cfg.package`.

**Type:** `signed integer`

**Default:**

```nix
cfg.package.schema_version
```

**Declared in:** [nixos/modules/services/networking/adguardhome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/adguardhome.nix)
