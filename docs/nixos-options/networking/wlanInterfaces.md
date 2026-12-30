---
title: "networking.wlanInterfaces"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.wlanInterfaces"
license: "MIT"
options: 7
---

# networking.wlanInterfaces

## `networking.wlanInterfaces`

Creating multiple WLAN interfaces on top of one physical WLAN device (NIC).

The name of the WLAN interface corresponds to the name of the attribute. A NIC is referenced by the persistent device name of the WLAN interface that `udev` assigns to a NIC by default. If a NIC supports multiple WLAN interfaces, then the one NIC can be used as `device` for multiple WLAN interfaces. If a NIC is used for creating WLAN interfaces, then the default WLAN interface with a persistent device name form `udev` is not created. A WLAN interface with the persistent name assigned from `udev` would have to be created explicitly.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  wlan-station0 = {
      device = "wlp6s0";
  };
  wlan-adhoc0 = {
      type = "ibss";
      device = "wlp6s0";
      mac = "02:00:00:00:00:01";
  };
  wlan-p2p0 = {
      device = "wlp6s0";
      mac = "02:00:00:00:00:02";
  };
  wlan-ap0 = {
      device = "wlp6s0";
      mac = "02:00:00:00:00:03";
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.wlanInterfaces.<name>.device`

The name of the underlying hardware WLAN device as assigned by `udev`.

**Type:** `string`

**Example:**

```nix
"wlp6s0"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.wlanInterfaces.<name>.flags`

Flags for interface of type `monitor`.

**Type:** `null or one of "none", "fcsfail", "control", "otherbss", "cook", "active"`

**Default:**

```nix
null
```

**Example:**

```nix
"control"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.wlanInterfaces.<name>.fourAddr`

Whether to enable `4-address mode` with type `managed`.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.wlanInterfaces.<name>.mac`

MAC address to use for the device. If `null`, then the MAC of the underlying hardware WLAN device is used.

INFO: Locally administered MAC addresses are of the form:

- x2:xx:xx:xx:xx:xx
- x6:xx:xx:xx:xx:xx
- xA:xx:xx:xx:xx:xx
- xE:xx:xx:xx:xx:xx

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"02:00:00:00:00:01"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.wlanInterfaces.<name>.meshID`

MeshID of interface with type `mesh`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.wlanInterfaces.<name>.type`

The type of the WLAN interface. The type has to be supported by the underlying hardware of the device.

**Type:** `one of "managed", "ibss", "monitor", "mesh", "wds"`

**Default:**

```nix
"managed"
```

**Example:**

```nix
"ibss"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
