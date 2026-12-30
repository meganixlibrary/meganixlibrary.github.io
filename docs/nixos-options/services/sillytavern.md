---
title: "services.sillytavern"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sillytavern"
license: "MIT"
options: 10
---

# services.sillytavern

## `services.sillytavern.enable`

Whether to enable sillytavern.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.package`

The sillytavern package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sillytavern
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.configFile`

Path to the SillyTavern configuration file.

**Type:** `absolute path`

**Default:**

```nix
${cfg.package}/lib/node_modules/sillytavern/config.yaml
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.group`

Group account under which the web-application run.

**Type:** `string`

**Default:**

```nix
"sillytavern"
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.listen`

Whether to listen on all network interfaces.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.listenAddressIPv4`

Specific IPv4 address to listen to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.listenAddressIPv6`

Specific IPv6 address to listen to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.port`

Port on which SillyTavern will listen.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
8045
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.user`

User account under which the web-application run.

**Type:** `string`

**Default:**

```nix
"sillytavern"
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)

## `services.sillytavern.whitelist`

Enables whitelist mode.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/sillytavern.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sillytavern.nix)
