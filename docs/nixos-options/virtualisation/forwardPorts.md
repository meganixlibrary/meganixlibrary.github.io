---
title: "virtualisation.forwardPorts"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.forwardPorts"
license: "MIT"
options: 7
---

# virtualisation.forwardPorts

## `virtualisation.forwardPorts`

When using the SLiRP user networking (default), this option allows to forward ports to/from the host/guest.

> **Warning:** If the NixOS firewall on the virtual machine is enabled, you also have to open the guest ports to enable the traffic between host and guest.

> **Note:** Currently QEMU supports only IPv4 forwarding.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ # forward local port 2222 -> 22, to ssh into the VM
  { from = "host"; host.port = 2222; guest.port = 22; }

  # forward local port 80 -> 10.0.2.10:80 in the VLAN
  { from = "guest";
    guest.address = "10.0.2.10"; guest.port = 80;
    host.address = "127.0.0.1"; host.port = 80;
  }
]
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.forwardPorts.*.from`

Controls the direction in which the ports are mapped:

- `"host"` means traffic from the host ports is forwarded to the given guest port.
- `"guest"` means traffic from the guest ports is forwarded to the given host port.

**Type:** `one of "host", "guest"`

**Default:**

```nix
"host"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.forwardPorts.*.guest.address`

The IPv4 address on the guest VLAN.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.forwardPorts.*.guest.port`

The guest port to be mapped.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.forwardPorts.*.host.address`

The IPv4 address of the host.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.forwardPorts.*.host.port`

The host port to be mapped.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.forwardPorts.*.proto`

The protocol to forward.

**Type:** `one of "tcp", "udp"`

**Default:**

```nix
"tcp"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)
