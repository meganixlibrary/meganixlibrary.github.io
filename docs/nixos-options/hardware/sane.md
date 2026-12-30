---
title: "hardware.sane"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.sane"
license: "MIT"
options: 22
---

# hardware.sane

## `hardware.sane.enable`

Enable support for SANE scanners.

> **Note:** Users in the "scanner" group will gain access to the scanner, or the "lp" group if it's also a printer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `hardware.sane.backends-package`

The sane-backends package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sane-backends
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `hardware.sane.brscan4.enable`

When enabled, will automatically register the "brscan4" sane backend and bring configuration files to their expected location.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan4.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan4.nix)

## `hardware.sane.brscan4.netDevices`

The list of network devices that will be registered against the brscan4 sane backend.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  office1 = {
    ip = "192.168.1.2";
    model = "MFC-7860DW";
  };
  office2 = {
    model = "MFC-7860DW";
    nodename = "BRW0080927AFBCE";
  };
}
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan4.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan4.nix)

## `hardware.sane.brscan4.netDevices.<name>.ip`

The ip address of the device. If undefined, you will have to provide a nodename.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"192.168.1.2"
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan4.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan4.nix)

## `hardware.sane.brscan4.netDevices.<name>.model`

The model of the network device.

**Type:** `string`

**Example:**

```nix
"MFC-7860DW"
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan4.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan4.nix)

## `hardware.sane.brscan4.netDevices.<name>.name`

The friendly name you give to the network device. If undefined, the name of attribute will be used.

**Type:** `string`

**Example:**

```nix
"office1"
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan4.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan4.nix)

## `hardware.sane.brscan4.netDevices.<name>.nodename`

The node name of the device. If undefined, you will have to provide an ip.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"BRW0080927AFBCE"
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan4.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan4.nix)

## `hardware.sane.brscan5.enable`

Whether to enable the Brother brscan5 sane backend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan5.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan5.nix)

## `hardware.sane.brscan5.netDevices`

The list of network devices that will be registered against the brscan5 sane backend.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  office1 = {
    ip = "192.168.1.2";
    model = "MFC-7860DW";
  };
  office2 = {
    model = "MFC-7860DW";
    nodename = "BRW0080927AFBCE";
  };
}
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan5.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan5.nix)

## `hardware.sane.brscan5.netDevices.<name>.ip`

The ip address of the device. If undefined, you will have to provide a nodename.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"192.168.1.2"
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan5.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan5.nix)

## `hardware.sane.brscan5.netDevices.<name>.model`

The model of the network device.

**Type:** `string`

**Example:**

```nix
"ADS-1200"
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan5.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan5.nix)

## `hardware.sane.brscan5.netDevices.<name>.name`

The friendly name you give to the network device. If undefined, the name of attribute will be used.

**Type:** `string`

**Example:**

```nix
"office1"
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan5.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan5.nix)

## `hardware.sane.brscan5.netDevices.<name>.nodename`

The node name of the device. If undefined, you will have to provide an ip.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"BRW0080927AFBCE"
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/brscan5.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/brscan5.nix)

## `hardware.sane.disabledDefaultBackends`

Names of backends which are enabled by default but should be disabled. See `$SANE_CONFIG_DIR/dll.conf` for the list of possible names.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "v4l"
]
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `hardware.sane.drivers.scanSnap.enable`

Whether to enable drivers for the Fujitsu ScanSnap scanners.

The driver files are unfree and extracted from the Windows driver image.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `hardware.sane.drivers.scanSnap.package`

The epjitsu package to use. Useful if you want to extract the driver files yourself.

The process is described in the `/etc/sane.d/epjitsu.conf` file in the `sane-backends` package.

**Type:** `package`

**Default:**

```nix
pkgs.sane-drivers.epjitsu
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `hardware.sane.dsseries.enable`

When enabled, will automatically register the "dsseries" SANE backend.

This supports the Brother DSmobile scanner series, including the DS-620, DS-720D, DS-820W, and DS-920DW scanners.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/sane_extra_backends/dsseries.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane_extra_backends/dsseries.nix)

## `hardware.sane.extraBackends`

Packages providing extra SANE backends to enable.

> **Note:** The example contains the package for HP scanners, and the package for Apple AirScan and Microsoft WSD support (supports many vendors/devices).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.hplipWithPlugin pkgs.sane-airscan ]
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `hardware.sane.netConf`

Network hosts that should be probed for remote scanners.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"192.168.0.16"
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `hardware.sane.openFirewall`

Open ports needed for discovery of scanners on the local network, e.g. needed for Canon scanners (BJNP protocol).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)

## `hardware.sane.snapshot`

Use a development snapshot of SANE scanner drivers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/sane.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/sane.nix)
