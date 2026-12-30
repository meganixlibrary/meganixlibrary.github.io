---
title: "services.wivrn"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wivrn"
license: "MIT"
options: 12
---

# services.wivrn

## `services.wivrn.enable`

Whether to enable WiVRn, an OpenXR streaming application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.package`

The wivrn package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wivrn
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.autoStart`

Whether to enable starting the service by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.config.enable`

Whether to enable configuration for WiVRn.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.config.json`

Configuration for WiVRn. The attributes are serialized to JSON in config.json. The server will fallback to default values for any missing attributes.

Like upstream, the application option is a list including the application and it's flags. In the case of the NixOS module however, the first element of the list must be a package. The module will assert otherwise. The application can be set to a single package because it gets passed to lib.toList, though this will not allow for flags to be passed.

WiVRn has good default configurations and most options can be configured at runtime so it is recommended to leave this empty and try the defaults before attempting manual configuration.

See <https://github.com/WiVRn/WiVRn/blob/master/docs/configuration.md>

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # left eye, hardware; right eye, software; transparency, hardware
  encoder = [
    {
      encoder = "vulkan";
      codec = "h265";
    }
    {
      encoder = "x264";
      codec = "h264";
    }
    {
      encoder = "vulkan";
      codec = "h265";
    }
  ];
  application = [ pkgs.wayvr ];
}
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.extraServerFlags`

Flags to add to the wivrn service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "--no-publish-service" ]
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.highPriority`

Whether to enable high priority capability for asynchronous reprojection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.monadoEnvironment`

Environment variables to be passed to the Monado environment.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.openFirewall`

Whether to enable the default ports in the firewall for the WiVRn server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.steam.enable`

Whether to enable Steam support.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.steam.package`

The steam package to use.

**Type:** `package`

**Default:**

```nix
pkgs.steam
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)

## `services.wivrn.steam.importOXRRuntimes`

Whether to enable Sets `PRESSURE_VESSEL_IMPORT_OPENXR_1_RUNTIMES` system-wide to allow Steam to automatically discover the WiVRn server.

Note that you may have to logout for this variable to be visible .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/wivrn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/wivrn.nix)
