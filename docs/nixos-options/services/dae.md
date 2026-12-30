---
title: "services.dae"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dae"
license: "MIT"
options: 10
---

# services.dae

## `services.dae.enable`

Whether to enable dae, a Linux high-performance transparent proxy solution based on eBPF.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.package`

The dae package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dae
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.assets`

Assets required to run dae.

**Type:** `list of absolute path`

**Default:**

```nix
with pkgs; [ v2ray-geoip v2ray-domain-list-community ]
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.assetsPath`

The path which contains geolocation database. This option will override `assets`.

**Type:** `string`

**Default:**

```nix
(symlinkJoin {
    name = "dae-assets";
    paths = assets;
})/share/v2ray
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.config`

WARNING: This option will expose store your config unencrypted world-readable in the nix store. Config text for dae.

See <https://github.com/daeuniverse/dae/blob/main/example.dae>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.configFile`

The path of dae config file, end with `.dae`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/your/config.dae"
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.disableTxChecksumIpGeneric`

See <https://github.com/daeuniverse/dae/issues/43>

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.openFirewall`

Open the firewall port.

**Type:** `submodule`

**Default:**

```nix
{
  enable = true;
  port = 12345;
}
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.openFirewall.enable`

Whether to enable opening `port` in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)

## `services.dae.openFirewall.port`

Port to be opened. Consist with field `tproxy_port` in config file.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/networking/dae.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dae.nix)
