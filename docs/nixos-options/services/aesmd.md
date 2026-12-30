---
title: "services.aesmd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.aesmd"
license: "MIT"
options: 8
---

# services.aesmd

## `services.aesmd.enable`

Whether to enable Intel's Architectural Enclave Service Manager (AESM) for Intel SGX.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/aesmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/aesmd.nix)

## `services.aesmd.package`

The sgx-psw package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sgx-psw
```

**Declared in:** [nixos/modules/services/security/aesmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/aesmd.nix)

## `services.aesmd.environment`

Additional environment variables to pass to the AESM service.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  AZDCAP_COLLATERAL_VERSION = "v2";
  AZDCAP_DEBUG_LOG_LEVEL = "INFO";
}
```

**Declared in:** [nixos/modules/services/security/aesmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/aesmd.nix)

## `services.aesmd.quoteProviderLibrary`

Custom quote provider library to use.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.sgx-azure-dcap-client
```

**Declared in:** [nixos/modules/services/security/aesmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/aesmd.nix)

## `services.aesmd.settings.defaultQuotingType`

Attestation quote type.

**Type:** `null or value "ecdsa_256" (singular enum)`

**Default:**

```nix
null
```

**Example:**

```nix
"ecdsa_256"
```

**Declared in:** [nixos/modules/services/security/aesmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/aesmd.nix)

## `services.aesmd.settings.proxy`

HTTP network proxy.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://proxy_url:1234"
```

**Declared in:** [nixos/modules/services/security/aesmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/aesmd.nix)

## `services.aesmd.settings.proxyType`

Type of proxy to use. The `default` uses the system's default proxy. If `direct` is given, uses no proxy. A value of `manual` uses the proxy from [`services.aesmd.settings.proxy`](#servicesaesmdsettingsproxy).

**Type:** `null or one of "default", "direct", "manual"`

**Default:**

```nix
if (cfg.settings.proxy != null) then "manual" else null
```

**Example:**

```nix
"default"
```

**Declared in:** [nixos/modules/services/security/aesmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/aesmd.nix)

## `services.aesmd.settings.qplLogLevel`

Log level for the default quote provider library.

**Type:** `null or one of "info", "error"`

**Default:**

```nix
null
```

**Example:**

```nix
"error"
```

**Declared in:** [nixos/modules/services/security/aesmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/aesmd.nix)
