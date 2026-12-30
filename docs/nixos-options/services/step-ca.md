---
title: "services.step-ca"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.step-ca"
license: "MIT"
options: 8
---

# services.step-ca

## `services.step-ca.enable`

Whether to enable the smallstep certificate authority server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/step-ca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/step-ca.nix)

## `services.step-ca.package`

The step-ca package to use.

**Type:** `package`

**Default:**

```nix
pkgs.step-ca
```

**Declared in:** [nixos/modules/services/security/step-ca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/step-ca.nix)

## `services.step-ca.address`

The address (without port) the certificate authority should listen at. This combined with [`services.step-ca.port`](#servicesstep-caport) overrides `services.step-ca.settings.address`.

**Type:** `string`

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/security/step-ca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/step-ca.nix)

## `services.step-ca.extraArgs`

Ad-hoc command-line arguments passed to the service at startup.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--resolver=10.1.2.3:53"
  "--quiet"
]
```

**Declared in:** [nixos/modules/services/security/step-ca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/step-ca.nix)

## `services.step-ca.intermediatePasswordFile`

Path to the file containing the password for the intermediate certificate private key.

> **Warning:** Make sure to use a quoted absolute path instead of a path literal to prevent it from being copied to the globally readable Nix store.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/smallstep-password"
```

**Declared in:** [nixos/modules/services/security/step-ca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/step-ca.nix)

## `services.step-ca.openFirewall`

Whether to enable opening the certificate authority server port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/step-ca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/step-ca.nix)

## `services.step-ca.port`

The port the certificate authority should listen on. This combined with [`services.step-ca.address`](#servicesstep-caaddress) overrides `services.step-ca.settings.address`.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
8443
```

**Declared in:** [nixos/modules/services/security/step-ca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/step-ca.nix)

## `services.step-ca.settings`

Settings that go into `ca.json`. See [the step-ca manual](https://smallstep.com/docs/step-ca/configuration) for more information. The easiest way to configure this module would be to run `step ca init` to generate `ca.json` and then import it using `builtins.fromJSON`. [This article](https://smallstep.com/docs/step-cli/basic-crypto-operations#run-an-offline-x509-certificate-authority) may also be useful if you want to customize certain aspects of certificate generation for your CA. You need to change the database storage path to `/var/lib/step-ca/db`.

> **Warning:** The `services.step-ca.settings.address` option will be ignored and overwritten by [`services.step-ca.address`](#servicesstep-caaddress) and [`services.step-ca.port`](#servicesstep-caport).

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/step-ca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/step-ca.nix)
