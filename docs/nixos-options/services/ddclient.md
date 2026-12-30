---
title: "services.ddclient"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ddclient"
license: "MIT"
options: 19
---

# services.ddclient

## `services.ddclient.enable`

Whether to synchronise your machine's IP address with a dynamic DNS provider (e.g. dyndns.org).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.package`

The ddclient executable package run by the service.

**Type:** `package`

**Default:**

```nix
pkgs.ddclient
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.configFile`

Path to configuration file. When set this overrides the generated configuration from module options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/root/nixos/secrets/ddclient.conf"
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.domains`

Domain name(s) to synchronize.

**Type:** `list of string`

**Default:**

```nix
[
  ""
]
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.extraConfig`

Extra configuration. Contents will be added verbatim to the configuration file.

> **Note:** `daemon` should not be added here because it does not work great with the systemd-timer approach the service uses.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.interval`

The interval at which to run the check and update. See `man 7 systemd.time` for the format.

**Type:** `string`

**Default:**

```nix
"10min"
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.passwordFile`

A file containing the password or a TSIG key in named format when using the nsupdate protocol.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.protocol`

Protocol to use with dynamic DNS provider (see <https://ddclient.net/protocols.html> ).

**Type:** `string`

**Default:**

```nix
"dyndns2"
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.quiet`

Print no messages for unnecessary updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.script`

script as required by some providers.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.secretsFile`

A file containing the secrets for the dynamic DNS provider. This file should contain lines of valid secrets in the format specified by the ddclient documentation. If this option is set, it overrides the `passwordFile` option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.server`

Server address.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.ssl`

Whether to use SSL/TLS to connect to dynamic DNS provider.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.use`

Method to determine the IP address to send to the dynamic DNS provider.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.username`

User name.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.usev4`

Method to determine the IPv4 address to send to the dynamic DNS provider. Only used if `use` is not set.

**Type:** `string`

**Default:**

```nix
"webv4, webv4=ipify-ipv4"
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.usev6`

Method to determine the IPv6 address to send to the dynamic DNS provider. Only used if `use` is not set.

**Type:** `string`

**Default:**

```nix
"webv6, webv6=ipify-ipv6"
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.verbose`

Print verbose information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)

## `services.ddclient.zone`

zone as required by some providers.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ddclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ddclient.nix)
