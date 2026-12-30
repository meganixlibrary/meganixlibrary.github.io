---
title: "services.crowdsec-firewall-bouncer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.crowdsec-firewall-bouncer"
license: "MIT"
options: 10
---

# services.crowdsec-firewall-bouncer

## `services.crowdsec-firewall-bouncer.enable`

Whether to enable CrowdSec Firewall Bouncer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.package`

The crowdsec-firewall-bouncer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.crowdsec-firewall-bouncer
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.createRulesets`

Whether to have the module create the appropriate firewall configuration based on the bouncer settings. You may disable this option to manually configure it.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.registerBouncer.enable`

Whether to automatically register the bouncer to the locally running `crowdsec` service.

When authenticating to an external CrowdSec API, you may use the [`services.crowdsec-firewall-bouncer.secrets.apiKeyPath`](#servicescrowdsec-firewall-bouncersecretsapikeypath) option instead.

**Type:** `boolean`

**Default:**

```nix
config.services.crowdsec.enable
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.registerBouncer.bouncerName`

Name to register the bouncer as to the CrowdSec API

**Type:** `non-empty string`

**Default:**

```nix
"crowdsec-firewall-bouncer"
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.secrets.apiKeyPath`

Path to the API key to authenticate with a local CrowdSec API.

You need to call `cscli bouncers add <bouncer-name>` to register the bouncer and get this API key.

When authenticating to the locally running `crowdsec` service, you may use the [`services.crowdsec-firewall-bouncer.registerBouncer.enable`](#servicescrowdsec-firewall-bouncerregisterbouncerenable) option instead.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.settings`

Settings for the main CrowdSec Firewall Bouncer.

Refer to the defaults at <https://github.com/crowdsecurity/cs-firewall-bouncer/blob/main/config/crowdsec-firewall-bouncer.yaml>.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.settings.api_key`

API key to authenticate with a local crowdsec API.

You need to call `cscli bouncers add <bouncer-name>` to register the bouncer and get this API key.

Setting this option will store this secret in the Nix store. Instead, you should set the `services.crowdsec-firewall-bouncer.secrets.apiKeyPath` option, which will read the value at runtime.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.settings.api_url`

URL of the local API.

**Type:** `string`

**Default:**

```nix
http://$\{config.services.crowdsec.settings.config.api.server.listen_uri}
```

**Example:**

```nix
"http://127.0.0.1:8080"
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)

## `services.crowdsec-firewall-bouncer.settings.mode`

Firewall mode to use.

**Type:** `string`

**Default:**

```nix
if config.networking.nftables.enable then "nftables" else "iptables"
```

**Declared in:** [nixos/modules/services/security/crowdsec-firewall-bouncer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/crowdsec-firewall-bouncer.nix)
