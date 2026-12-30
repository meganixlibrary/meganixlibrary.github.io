---
title: "services.strongswan-swanctl.swanctl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.strongswan-swanctl.swanctl"
license: "MIT"
options: 55
part_of: "services/strongswan-swanctl.md"
---

# services.strongswan-swanctl.swanctl

**Parts of this page:**

- [services.strongswan-swanctl.swanctl.connections](swanctl/connections.md): 112 options on 2 pages

## `services.strongswan-swanctl.swanctl.authorities`

Section defining complementary attributes of certification authorities, each in its own subsection with an arbitrary yet unique name

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.authorities.<name>.cacert`

The certificates may use a relative path from the swanctl `x509ca` directory or an absolute path.

Configure one of `cacert`, `file`, or `handle` per section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.authorities.<name>.cert_uri_base`

Defines the base URI for the Hash and URL feature supported by IKEv2. Instead of exchanging complete certificates, IKEv2 allows one to send an URI that resolves to the DER encoded certificate. The certificate URIs are built by appending the SHA1 hash of the DER encoded certificates to this base URI.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.authorities.<name>.crl_uris`

List of CRL distribution points (ldap, http, or file URI).

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.authorities.<name>.file`

Absolute path to the certificate to load. Passed as-is to the daemon, so it must be readable by it. Be aware that only the first certificate from a PEM-encoded certificate bundle is loaded.

Configure either this or `handle`, but not both, in one section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.authorities.<name>.handle`

Hex-encoded CKA_ID or handle of the certificate on a token or TPM, respectively.

Configure either this or `file`, but not both, in one section.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.authorities.<name>.module`

Optional PKCS#11 module name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.authorities.<name>.ocsp_uris`

List of OCSP URIs.

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.authorities.<name>.slot`

Optional slot number of the token that stores the certificate.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools`

Section defining named pools. Named pools may be referenced by connections with the pools option to assign virtual IPs and other configuration attributes. Each pool must have a unique name (denoted \<name> below).

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.addrs`

Addresses allocated in pool.

Subnet or range defining addresses allocated in pool. Accepts a single CIDR subnet defining the pool to allocate addresses from or an address range (\<from>-\<to>). If the address in CIDR notation is not the network ID of the subnet (e.g. 10.1.0.5/24 instead of 10.1.0.0/24), addresses below it won't be allocated to clients (they could e.g. be assigned manually to internal hosts like the VPN server itself). Pools must be unique and non-overlapping

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.dhcp`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.dns`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.nbns`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.netmask`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.p_cscf`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.server`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.split_exclude`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.split_include`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.pools.<name>.subnet`

Address or CIDR subnets

StrongSwan default: `[]`

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.eap`

EAP secret section for a specific secret. Each EAP secret is defined in a unique section having the `eap` prefix. EAP secrets are used for XAuth authentication as well.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.eap.<name>.id`

Identity the EAP/XAuth secret belongs to. Multiple unique identities may be specified, each having an `id` prefix, if a secret is shared between multiple users.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.eap.<name>.secret`

Value of the EAP/XAuth secret. It may either be an ASCII string, a hex encoded string if it has a 0x prefix or a Base64 encoded string if it has a 0s prefix in its value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ecdsa`

Private key decryption passphrase for a key in the `ecdsa` folder.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ecdsa.<name>.file`

File name in the `ecdsa` folder for which this passphrase should be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ecdsa.<name>.secret`

Value of decryption passphrase for ECDSA key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ike`

IKE preshared secret section for a specific secret. Each IKE PSK is defined in a unique section having the `ike` prefix.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ike.<name>.id`

IKE identity the IKE preshared secret belongs to. Multiple unique identities may be specified, each having an `id` prefix, if a secret is shared between multiple peers.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ike.<name>.secret`

Value of the IKE preshared secret. It may either be an ASCII string, a hex encoded string if it has a 0x prefix or a Base64 encoded string if it has a 0s prefix in its value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ntlm`

NTLM secret section for a specific secret. Each NTLM secret is defined in a unique section having the `ntlm` prefix. NTLM secrets may only be used for EAP-MSCHAPv2 authentication.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ntlm.<name>.id`

Identity the NTLM secret belongs to. Multiple unique identities may be specified, each having an id prefix, if a secret is shared between multiple users.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ntlm.<name>.secret`

Value of the NTLM secret, which is the NT Hash of the actual secret, that is, MD4(UTF-16LE(secret)). The resulting 16-byte value may either be given as a hex encoded string with a 0x prefix or as a Base64 encoded string with a 0s prefix.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.pkcs12`

PKCS#12 decryption passphrase for a container in the `pkcs12` folder.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.pkcs12.<name>.file`

File name in the `pkcs12` folder for which this passphrase should be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.pkcs12.<name>.secret`

Value of decryption passphrase for PKCS#12 container.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.pkcs8`

Private key decryption passphrase for a key in the `pkcs8` folder.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.pkcs8.<name>.file`

File name in the `pkcs8` folder for which this passphrase should be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.pkcs8.<name>.secret`

Value of decryption passphrase for PKCS#8 key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ppk`

Postquantum Preshared Key (PPK) section for a specific secret. Each PPK is defined in a unique section having the `ppk` prefix.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ppk.<name>.id`

PPK identity the PPK belongs to. Multiple unique identities may be specified, each having an `id` prefix, if a secret is shared between multiple peers.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.ppk.<name>.secret`

Value of the PPK. It may either be an ASCII string, a hex encoded string if it has a `0x` prefix or a Base64 encoded string if it has a `0s` prefix in its value. Should have at least 256 bits of entropy for 128-bit security.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.private`

Private key decryption passphrase for a key in the `private` folder.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.private.<name>.file`

File name in the private folder for which this passphrase should be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.private.<name>.secret`

Value of decryption passphrase for private key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.rsa`

Private key decryption passphrase for a key in the `rsa` folder.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.rsa.<name>.file`

File name in the `rsa` folder for which this passphrase should be used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.rsa.<name>.secret`

Value of decryption passphrase for RSA key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.token`

Definition for a private key that's stored on a token/smartcard/TPM.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.token.<name>.handle`

Hex-encoded CKA_ID or handle of the private key on the token or TPM, respectively.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.token.<name>.module`

Optional PKCS#11 module name to access the token.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.token.<name>.pin`

Optional PIN required to access the key on the token. If none is provided the user is prompted during an interactive `--load-creds` call.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.token.<name>.slot`

Optional slot number to access the token.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.xauth`

EAP secret section for a specific secret. Each EAP secret is defined in a unique section having the `eap` prefix. EAP secrets are used for XAuth authentication as well.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.xauth.<name>.id`

Identity the EAP/XAuth secret belongs to. Multiple unique identities may be specified, each having an `id` prefix, if a secret is shared between multiple users.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)

## `services.strongswan-swanctl.swanctl.secrets.xauth.<name>.secret`

Value of the EAP/XAuth secret. It may either be an ASCII string, a hex encoded string if it has a 0x prefix or a Base64 encoded string if it has a 0s prefix in its value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/strongswan-swanctl/module.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/strongswan-swanctl/module.nix)
