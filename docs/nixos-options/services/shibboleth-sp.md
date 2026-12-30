---
title: "services.shibboleth-sp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.shibboleth-sp"
license: "MIT"
options: 5
---

# services.shibboleth-sp

## `services.shibboleth-sp.enable`

Whether to enable the shibboleth service

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/shibboleth-sp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/shibboleth-sp.nix)

## `services.shibboleth-sp.configFile`

Path to shibboleth config file

**Type:** `absolute path`

**Example:**

```nix
"${pkgs.shibboleth-sp}/etc/shibboleth/shibboleth2.xml"
```

**Declared in:** [nixos/modules/services/security/shibboleth-sp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/shibboleth-sp.nix)

## `services.shibboleth-sp.fastcgi.enable`

Whether to include the shibauthorizer and shibresponder FastCGI processes

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/shibboleth-sp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/shibboleth-sp.nix)

## `services.shibboleth-sp.fastcgi.shibAuthorizerPort`

Port for shibauthorizer FastCGI process to bind to

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9100
```

**Declared in:** [nixos/modules/services/security/shibboleth-sp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/shibboleth-sp.nix)

## `services.shibboleth-sp.fastcgi.shibResponderPort`

Port for shibauthorizer FastCGI process to bind to

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9101
```

**Declared in:** [nixos/modules/services/security/shibboleth-sp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/shibboleth-sp.nix)
