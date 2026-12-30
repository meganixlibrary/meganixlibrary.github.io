---
title: "networking.supplicant"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.supplicant"
license: "MIT"
options: 10
---

# networking.supplicant

## `networking.supplicant`

Interfaces for which to start `wpa_supplicant`. The supplicant is used to scan for and associate with wireless networks, or to authenticate with 802.1x capable network switches.

The value of this option is an attribute set. Each attribute configures a `wpa_supplicant` service, where the attribute name specifies the name of the interface that `wpa_supplicant` operates on. The attribute name can be a space-separated list of interfaces. The attribute names `WLAN`, `LAN` and `DBUS` have a special meaning. `WLAN` and `LAN` are configurations for universal `wpa_supplicant` service that is started for each WLAN interface or for each LAN interface, respectively. `DBUS` defines a device-unrelated `wpa_supplicant` service that can be accessed through `D-Bus`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "wlan0 wlan1" = {
    configFile.path = "/etc/wpa_supplicant.conf";
    userControlled.group = "network";
    extraConf = ''
      ap_scan=1
      p2p_disabled=1
    '';
    extraCmdArgs = "-u -W";
    bridge = "br0";
  };
}
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.bridge`

Name of the bridge interface that wpa_supplicant should listen at.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.configFile.path`

External `wpa_supplicant.conf` configuration file. The configuration options defined declaratively within `networking.supplicant` have precedence over options defined in `configFile`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
/etc/wpa_supplicant.conf
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.configFile.writable`

Whether the configuration file at `configFile.path` should be written to by `wpa_supplicant`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.driver`

Force a specific wpa_supplicant driver.

**Type:** `null or string`

**Default:**

```nix
"nl80211,wext"
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.extraCmdArgs`

Command line arguments to add when executing `wpa_supplicant`.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"-e/run/wpa_supplicant/entropy.bin"
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.extraConf`

Configuration options for `wpa_supplicant.conf`. Options defined here have precedence over options in `configFile`. NOTE: Do not write sensitive data into `extraConf` as it will be world-readable in the `nix-store`. For sensitive information use the `configFile` instead.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  ap_scan=1
  device_name=My-NixOS-Device
  device_type=1-0050F204-1
  driver_param=use_p2p_group_interface=1
  disable_scan_offload=1
  p2p_listen_reg_class=81
  p2p_listen_channel=1
  p2p_oper_reg_class=81
  p2p_oper_channel=1
  manufacturer=NixOS
  model_name=NixOS_Unstable
  model_number=2015
''
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.userControlled.enable`

Allow normal users to control wpa_supplicant through wpa_gui or wpa_cli. This is useful for laptop users that switch networks a lot and don't want to depend on a large package such as NetworkManager just to pick nearby access points.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.userControlled.group`

Members of this group can control wpa_supplicant.

**Type:** `string`

**Default:**

```nix
"wheel"
```

**Example:**

```nix
"network"
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)

## `networking.supplicant.<name>.userControlled.socketDir`

Directory of sockets for controlling wpa_supplicant.

**Type:** `string`

**Default:**

```nix
"/run/wpa_supplicant"
```

**Declared in:** [nixos/modules/services/networking/supplicant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/supplicant.nix)
