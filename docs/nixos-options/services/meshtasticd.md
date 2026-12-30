---
title: "services.meshtasticd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.meshtasticd"
license: "MIT"
options: 7
---

# services.meshtasticd

## `services.meshtasticd.enable`

Whether to enable Meshtastic daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/meshtasticd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/meshtasticd.nix)

## `services.meshtasticd.package`

The meshtasticd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.meshtasticd
```

**Declared in:** [nixos/modules/services/networking/meshtasticd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/meshtasticd.nix)

## `services.meshtasticd.dataDir`

The data directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/meshtasticd"
```

**Declared in:** [nixos/modules/services/networking/meshtasticd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/meshtasticd.nix)

## `services.meshtasticd.group`

Group meshtasticd runs as.

**Type:** `string`

**Default:**

```nix
"meshtasticd"
```

**Declared in:** [nixos/modules/services/networking/meshtasticd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/meshtasticd.nix)

## `services.meshtasticd.port`

Port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4403
```

**Declared in:** [nixos/modules/services/networking/meshtasticd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/meshtasticd.nix)

## `services.meshtasticd.settings`

The Meshtastic configuration file.

An example of configuration can be found at <https://github.com/meshtastic/firmware/blob/develop/bin/config-dist.yaml>

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Example:**

```nix
Lora = {
  Module = "auto";
};
Webserver = {
  Port = 9443;
  RootPath = pkgs.meshtastic-web;
};
General = {
  MaxNodes = 200;
  MaxMessageQueue = 100;
  MACAddressSource = "eth0";
};
```

**Declared in:** [nixos/modules/services/networking/meshtasticd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/meshtasticd.nix)

## `services.meshtasticd.user`

User meshtasticd runs as.

**Type:** `string`

**Default:**

```nix
"meshtasticd"
```

**Declared in:** [nixos/modules/services/networking/meshtasticd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/meshtasticd.nix)
