---
title: "services.nifi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nifi"
license: "MIT"
options: 13
---

# services.nifi

## `services.nifi.enable`

Whether to enable Apache NiFi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.enableHTTPS`

Enable HTTPS protocol. Don\`t use in production.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.package`

The nifi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nifi
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.group`

Group account where Apache NiFi runs.

**Type:** `string`

**Default:**

```nix
"nifi"
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.initJavaHeapSize`

Set the initial heap size for the JVM in MB.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
1024
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.initPasswordFile`

nitial password for Apache NiFi. Password must be at least 12 characters.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/nifi/password-nifi"
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.initUser`

Initial user account for Apache NiFi. Username must be at least 4 characters.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.listenHost`

Bind to an ip for Apache NiFi web-ui.

**Type:** `string`

**Default:**

```nix
if config.services.nifi.enableHTTPS
then "0.0.0.0"
else "127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.listenPort`

Bind to a port for Apache NiFi web-ui.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if config.services.nifi.enableHTTPS
then "8443"
else "8000"
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.maxJavaHeapSize`

Set the initial heap size for the JVM in MB.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
2048
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.proxyHost`

Allow requests from a specific host.

**Type:** `null or string`

**Default:**

```nix
if config.services.nifi.enableHTTPS
then "0.0.0.0"
else null
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.proxyPort`

Allow requests from a specific port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if config.services.nifi.enableHTTPS
then "8443"
else null
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)

## `services.nifi.user`

User account where Apache NiFi runs.

**Type:** `string`

**Default:**

```nix
"nifi"
```

**Declared in:** [nixos/modules/services/web-apps/nifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nifi.nix)
