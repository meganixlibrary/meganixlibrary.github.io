---
title: "services.mirakurun"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mirakurun"
license: "MIT"
options: 8
---

# services.mirakurun

## `services.mirakurun.enable`

Whether to enable the Mirakurun DVR Tuner Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/mirakurun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mirakurun.nix)

## `services.mirakurun.allowSmartCardAccess`

Install polkit rules to allow Mirakurun to access smart card readers which is commonly used along with tuner devices.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/mirakurun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mirakurun.nix)

## `services.mirakurun.channelSettings`

Options which are added to channels.yml. If none is specified, it will automatically be generated at runtime.

Documentation: <https://github.com/Chinachu/Mirakurun/blob/master/doc/Configuration.md>

**Type:** `null or YAML 1.1 value`

**Default:**

```nix
null
```

**Example:**

```nix
[
  {
    name = "channel";
    types = "GR";
    channel = "0";
  }
];
```

**Declared in:** [nixos/modules/services/video/mirakurun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mirakurun.nix)

## `services.mirakurun.openFirewall`

Open ports in the firewall for Mirakurun.

> **Warning:** Exposing Mirakurun to the open internet is generally advised against. Only use it inside a trusted local network, or consider putting it behind a VPN if you want remote access.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/video/mirakurun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mirakurun.nix)

## `services.mirakurun.port`

Port to listen on. If `null`, it won't listen on any port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
40772
```

**Declared in:** [nixos/modules/services/video/mirakurun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mirakurun.nix)

## `services.mirakurun.serverSettings`

Options for server.yml.

Documentation: <https://github.com/Chinachu/Mirakurun/blob/master/doc/Configuration.md>

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  highWaterMark = 25165824;
  overflowTimeLimit = 30000;
};
```

**Declared in:** [nixos/modules/services/video/mirakurun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mirakurun.nix)

## `services.mirakurun.tunerSettings`

Options which are added to tuners.yml. If none is specified, it will automatically be generated at runtime.

Documentation: <https://github.com/Chinachu/Mirakurun/blob/master/doc/Configuration.md>

**Type:** `null or YAML 1.1 value`

**Default:**

```nix
null
```

**Example:**

```nix
[
  {
    name = "tuner-name";
    types = [ "GR" "BS" "CS" "SKY" ];
    dvbDevicePath = "/dev/dvb/adapterX/dvrX";
  }
];
```

**Declared in:** [nixos/modules/services/video/mirakurun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mirakurun.nix)

## `services.mirakurun.unixSocket`

Path to unix socket to listen on. If `null`, it won't listen on any unix sockets.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/run/mirakurun/mirakurun.sock"
```

**Declared in:** [nixos/modules/services/video/mirakurun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mirakurun.nix)
