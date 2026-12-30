---
title: "hardware.cpu"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.cpu"
license: "MIT"
options: 25
---

# hardware.cpu

## `hardware.cpu.amd.microcodePackage`

The microcode-amd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.microcode-amd
```

**Declared in:** [nixos/modules/hardware/cpu/amd-microcode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-microcode.nix)

## `hardware.cpu.amd.ryzen-smu.enable`

Whether to enable ryzen_smu, a linux kernel driver that exposes access to the SMU (System Management Unit) for certain AMD Ryzen Processors.

WARNING: Damage cause by use of your AMD processor outside of official AMD specifications or outside of factory settings are not covered under any AMD product warranty and may not be covered by your board or system manufacturer's warranty .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/cpu/amd-ryzen-smu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-ryzen-smu.nix)

## `hardware.cpu.amd.sev.enable`

Whether to enable access to the AMD SEV device.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/cpu/amd-sev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-sev.nix)

## `hardware.cpu.amd.sev.group`

Group to assign to the SEV device.

**Type:** `string`

**Default:**

```nix
"sev"
```

**Declared in:** [nixos/modules/hardware/cpu/amd-sev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-sev.nix)

## `hardware.cpu.amd.sev.mode`

Mode to set for the SEV device.

**Type:** `string`

**Default:**

```nix
"0660"
```

**Declared in:** [nixos/modules/hardware/cpu/amd-sev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-sev.nix)

## `hardware.cpu.amd.sev.user`

Owner to assign to the SEV device.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/hardware/cpu/amd-sev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-sev.nix)

## `hardware.cpu.amd.sevGuest.enable`

Whether to enable access to the AMD SEV guest device.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/cpu/amd-sev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-sev.nix)

## `hardware.cpu.amd.sevGuest.group`

Group to assign to the SEV guest device.

**Type:** `string`

**Default:**

```nix
"sev-guest"
```

**Declared in:** [nixos/modules/hardware/cpu/amd-sev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-sev.nix)

## `hardware.cpu.amd.sevGuest.mode`

Mode to set for the SEV guest device.

**Type:** `string`

**Default:**

```nix
"0660"
```

**Declared in:** [nixos/modules/hardware/cpu/amd-sev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-sev.nix)

## `hardware.cpu.amd.sevGuest.user`

Owner to assign to the SEV guest device.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/hardware/cpu/amd-sev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-sev.nix)

## `hardware.cpu.amd.updateMicrocode`

Update the CPU microcode for AMD processors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/cpu/amd-microcode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/amd-microcode.nix)

## `hardware.cpu.intel.microcodePackage`

The microcode-intel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.microcode-intel
```

**Declared in:** [nixos/modules/hardware/cpu/intel-microcode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/intel-microcode.nix)

## `hardware.cpu.intel.npu.enable`

Whether to enable Intel NPU support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/cpu/intel-npu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/intel-npu.nix)

## `hardware.cpu.intel.sgx.enableDcapCompat`

Whether to enable backward compatibility for SGX software build for the out-of-tree Intel SGX DCAP driver.

Creates symbolic links for the SGX devices `/dev/sgx_enclave` and `/dev/sgx_provision` to make them available as `/dev/sgx/enclave` and `/dev/sgx/provision`, respectively.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/cpu/intel-sgx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/intel-sgx.nix)

## `hardware.cpu.intel.sgx.provision.enable`

Whether to enable access to the Intel SGX provisioning device.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/cpu/intel-sgx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/intel-sgx.nix)

## `hardware.cpu.intel.sgx.provision.group`

Group to assign to the SGX provisioning device.

**Type:** `string`

**Default:**

```nix
"sgx_prv"
```

**Declared in:** [nixos/modules/hardware/cpu/intel-sgx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/intel-sgx.nix)

## `hardware.cpu.intel.sgx.provision.mode`

Mode to set for the SGX provisioning device.

**Type:** `string`

**Default:**

```nix
"0660"
```

**Declared in:** [nixos/modules/hardware/cpu/intel-sgx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/intel-sgx.nix)

## `hardware.cpu.intel.sgx.provision.user`

Owner to assign to the SGX provisioning device.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/hardware/cpu/intel-sgx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/intel-sgx.nix)

## `hardware.cpu.intel.updateMicrocode`

Update the CPU microcode for Intel processors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/cpu/intel-microcode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/intel-microcode.nix)

## `hardware.cpu.x86.msr.enable`

Whether to enable the `msr` (Model-Specific Registers) kernel module and configure `udev` rules for its devices (usually `/dev/cpu/*/msr`).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/cpu/x86-msr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/x86-msr.nix)

## `hardware.cpu.x86.msr.group`

Group to set for devices of the `msr` kernel subsystem.

**Type:** `string`

**Default:**

```nix
"msr"
```

**Example:**

```nix
"users"
```

**Declared in:** [nixos/modules/hardware/cpu/x86-msr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/x86-msr.nix)

## `hardware.cpu.x86.msr.mode`

Mode to set for devices of the `msr` kernel subsystem.

**Type:** `string`

**Default:**

```nix
"0640"
```

**Example:**

```nix
"0660"
```

**Declared in:** [nixos/modules/hardware/cpu/x86-msr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/x86-msr.nix)

## `hardware.cpu.x86.msr.owner`

Owner to set for devices of the `msr` kernel subsystem.

**Type:** `string`

**Default:**

```nix
"root"
```

**Example:**

```nix
"alice"
```

**Declared in:** [nixos/modules/hardware/cpu/x86-msr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/x86-msr.nix)

## `hardware.cpu.x86.msr.settings`

Parameters for the `msr` kernel module.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/hardware/cpu/x86-msr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/x86-msr.nix)

## `hardware.cpu.x86.msr.settings.allow-writes`

Whether to allow writes to MSRs (`"on"`) or not (`"off"`).

**Type:** `null or one of "on", "off"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/cpu/x86-msr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/cpu/x86-msr.nix)
