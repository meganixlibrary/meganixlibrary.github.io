---
title: "networking.vswitches"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.vswitches"
license: "MIT"
options: 10
---

# networking.vswitches

## `networking.vswitches`

This option allows you to define Open vSwitches that connect physical networks together. The value of this option is an attribute set. Each attribute specifies a vswitch, with the attribute name specifying the name of the vswitch's network interface.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  vs0 = {
    interfaces = {
      eth0 = { };
      lo1 = {
        type = "internal";
      };
    };
  };
  vs1 = {
    interfaces = [
      {
        name = "eth2";
      }
      {
        name = "lo2";
        type = "internal";
      }
    ];
  };
}
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.controllers`

Specify the controller targets. For the allowed options see `man 8 ovs-vsctl`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "ptcp:6653:[::1]"
]
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.extraOvsctlCmds`

Commands to manipulate the Open vSwitch database. Every line executed with `ovs-vsctl`. All commands are bundled together with the operations for adding the interfaces into one atomic operation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  set-fail-mode <switch_name> secure
  set Bridge <switch_name> stp_enable=true
''
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.interfaces`

The physical network interfaces connected by the vSwitch.

**Type:** `attribute set of (submodule)`

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.interfaces.<name>.name`

Name of the interface

**Type:** `string`

**Example:**

```nix
"eth0"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.interfaces.<name>.type`

Openvswitch type to assign to interface

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"internal"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.interfaces.<name>.vlan`

Vlan tag to apply to interface

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
10
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.openFlowRules`

OpenFlow rules to insert into the Open vSwitch. All `openFlowRules` are loaded with `ovs-ofctl` within one atomic operation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  actions=normal
''
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.openFlowVersion`

Version of OpenFlow protocol to use when communicating with the switch internally (e.g. with `openFlowRules`).

**Type:** `string`

**Default:**

```nix
"OpenFlow13"
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)

## `networking.vswitches.<name>.supportedOpenFlowVersions`

Supported versions to enable on this switch.

**Type:** `list of string`

**Default:**

```nix
[
  "OpenFlow13"
]
```

**Example:**

```nix
[
  "OpenFlow10"
  "OpenFlow13"
  "OpenFlow14"
]
```

**Declared in:** [nixos/modules/tasks/network-interfaces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/network-interfaces.nix)
