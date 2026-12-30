---
title: "virtualisation.tpm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.tpm"
license: "MIT"
options: 4
---

# virtualisation.tpm

## `virtualisation.tpm.enable`

Whether to enable a TPM device in the virtual machine with a driver, using swtpm.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.tpm.package`

The swtpm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.swtpm
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.tpm.deviceModel`

QEMU device model for the TPM, uses the appropriate default based on th guest platform system and the package passed.

**Type:** `string`

**Default:**

```nix
''
  Based on the guest platform Linux system:
  
  - `tpm-tis` for (i686, x86_64)
  - `tpm-spapr` for ppc64
  - `tpm-tis-device` for (armv7, aarch64)
''
```

**Example:**

```nix
"tpm-tis-device"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.tpm.provisioning`

Script to provision the TPM before control is handed off to the VM.

`TPM2TOOLS_TCTI` will be provided to configure tpm2-tools to use the swtpm instance transparently. `TCTI` is also provided as a generic value, consumer is expected to re-export it however it may need (`TPM2OPENSSL_TCTI`, `TPM2_PKCS11_TCTI`, ...).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
tpm2_nvdefine 0xcafecafe \
  -C o \
  -a "ownerread|policyread|policywrite|ownerwrite|authread|authwrite"
echo "foobar" | tpm2_nvwrite 0xcafecafe -C o
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)
