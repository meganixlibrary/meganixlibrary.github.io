---
title: "security.tpm2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.tpm2"
license: "MIT"
options: 23
---

# security.tpm2

## `security.tpm2.enable`

Whether to enable Trusted Platform Module 2 support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.abrmd.enable`

Whether to enable Trusted Platform 2 userspace resource manager daemon .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.abrmd.package`

The tpm2-abrmd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tpm2-abrmd
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.applyUdevRules`

Whether to make the /dev/tpm\[0-9\] devices accessible by the tssUser, or the /dev/tpmrm\[0-9\] by tssGroup respectively

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.ekCertLess`

A switch to disable Endorsement Key (EK) certificate verification.

A value of null indicates that the generated fapi config file does not contain a ek_cert_less key. The effect of not having that key at all is the same as setting its value to false.

A value of false means that the tss2 cli will not work if there is no EK Cert installed, or if the installed EK Cert can't be validated.

A value of true means that the tss2 cli will work even if there's no EK cert installed.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.ekFingerprint`

The fingerprint of the endorsement key.

A value of null means that you have chosen not to specify the expected fingerprint of the EK. You can still have an endorsement key, it just won't get checked to see if it's fingerprint matches a particular value before being used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.firmwareLogFile`

The binary bios measurements.

**Type:** `string`

**Default:**

```nix
"/sys/kernel/security/tpm0/binary_bios_measurements"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.imaLogFile`

The binary IMA measurements (Integrity Measurement Architecture).

**Type:** `string`

**Default:**

```nix
"/sys/kernel/security/ima/binary_runtime_measurements"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.logDir`

The directory for the event log.

**Type:** `string`

**Default:**

```nix
"/var/log/tpm2-tss/eventlog/"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.profileDir`

Directory that contains all cryptographic profiles known to FAPI.

**Type:** `string`

**Default:**

```nix
${pkgs.tpm2-tss}/etc/fapi-profiles/
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.profileName`

Name of the default cryptographic profile chosen from the profile_dir directory.

**Type:** `string`

**Default:**

```nix
"P_ECCP256SHA256"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.systemDir`

The directory where system objects, policies, and imported objects are stored.

**Type:** `string`

**Default:**

```nix
"/var/lib/tpm2-tss/keystore"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.systemPcrs`

The PCR registers which are used by the system.

**Type:** `list of signed integer`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.tcti`

The TCTI which will be used.

An empty string indicates no TCTI is specified by the FAPI config.

If not specified in the FAPI config it can be specified by environment variable (TPM2TOOLS_TCTI, TPM2_PKCS11_TCTI, etc) or a TCTI will be chosen by the FAPI library by searching for tabrmd, device, and mssim TCTIs in that order.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"device:/dev/tpmrm0"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.fapi.userDir`

The directory where user objects are stored.

**Type:** `string`

**Default:**

```nix
"~/.local/share/tpm2-tss/user/keystore/"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.pkcs11.enable`

Whether to enable TPM2 PKCS#11 tool and shared library in system path (`/run/current-system/sw/lib/libtpm2_pkcs11.so`) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.pkcs11.package`

tpm2-pkcs11 package to use

**Type:** `package`

**Default:**

```nix
if config.security.tpm2.abrmd.enable then pkgs.tpm2-pkcs11.abrmd else pkgs.tpm2-pkcs11
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.tctiEnvironment.enable`

Set common TCTI environment variables to the specified value. The variables are

- `TPM2TOOLS_TCTI`
- `TPM2_PKCS11_TCTI`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.tctiEnvironment.deviceConf`

Configuration part of the device TCTI, e.g. the path to the TPM device. Applies if interface is set to "device". The format is specified in the [ tpm2-tools repository](https://github.com/tpm2-software/tpm2-tools/blob/master/man/common/tcti.md#tcti-options).

**Type:** `string`

**Default:**

```nix
"/dev/tpmrm0"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.tctiEnvironment.interface`

The name of the TPM command transmission interface (TCTI) library to use.

**Type:** `one of "tabrmd", "device"`

**Default:**

```nix
"device"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.tctiEnvironment.tabrmdConf`

Configuration part of the tabrmd TCTI, like the D-Bus bus name. Applies if interface is set to "tabrmd". The format is specified in the [ tpm2-tools repository](https://github.com/tpm2-software/tpm2-tools/blob/master/man/common/tcti.md#tcti-options).

**Type:** `string`

**Default:**

```nix
"bus_name=com.intel.tss2.Tabrmd"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.tssGroup`

Group of the tpm kernel resource manager (tpmrm) device-group, set if applyUdevRules is set.

**Type:** `null or string`

**Default:**

```nix
"tss"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)

## `security.tpm2.tssUser`

Name of the tpm device-owner and service user, set if applyUdevRules is set.

**Type:** `null or string`

**Default:**

```nix
if config.security.tpm2.abrmd.enable then "tss" else "root"
```

**Declared in:** [nixos/modules/security/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/tpm2.nix)
