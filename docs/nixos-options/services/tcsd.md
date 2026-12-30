---
title: "services.tcsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tcsd"
license: "MIT"
options: 9
---

# services.tcsd

## `services.tcsd.enable`

Whether to enable tcsd, a Trusted Computing management service that provides TCG Software Stack (TSS). The tcsd daemon is the only portal to the Trusted Platform Module (TPM), a hardware chip on the motherboard.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)

## `services.tcsd.conformanceCred`

Path to the conformance credential for your TPM. See also the platformCred option

**Type:** `absolute path`

**Default:**

```nix
"${config.services.tcsd.stateDir}/conformance.cert"
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)

## `services.tcsd.endorsementCred`

Path to the endorsement credential for your TPM. See also the platformCred option

**Type:** `absolute path`

**Default:**

```nix
"${config.services.tcsd.stateDir}/endorsement.cert"
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)

## `services.tcsd.firmwarePCRs`

PCR indices used in the TPM for firmware measurements.

**Type:** `string`

**Default:**

```nix
"0,1,2,3,4,5,6,7"
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)

## `services.tcsd.group`

Group account under which tcsd runs.

**Type:** `string`

**Default:**

```nix
"tss"
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)

## `services.tcsd.kernelPCRs`

PCR indices used in the TPM for kernel measurements.

**Type:** `string`

**Default:**

```nix
"8,9,10,11,12"
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)

## `services.tcsd.platformCred`

Path to the platform credential for your TPM. Your TPM manufacturer may have provided you with a set of credentials (certificates) that should be used when creating identities using your TPM. When a user of your TPM makes an identity, this credential will be encrypted as part of that process. See the 1.1b TPM Main specification section 9.3 for information on this process.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.tcsd.stateDir}/platform.cert"
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)

## `services.tcsd.stateDir`

The location of the system persistent storage file. The system persistent storage file holds keys and data across restarts of the TCSD and system reboots.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/tpm"
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)

## `services.tcsd.user`

User account under which tcsd runs.

**Type:** `string`

**Default:**

```nix
"tss"
```

**Declared in:** [nixos/modules/services/hardware/tcsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/tcsd.nix)
