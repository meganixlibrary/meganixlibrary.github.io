---
title: "services.microsocks"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.microsocks"
license: "MIT"
options: 12
---

# services.microsocks

## `services.microsocks.enable`

Whether to enable Tiny, portable SOCKS5 server with very moderate resource usage.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.package`

The microsocks package to use.

**Type:** `package`

**Default:**

```nix
pkgs.microsocks
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.authOnce`

If true, once a specific ip address authed successfully with user/pass, it is added to a whitelist and may use the proxy without auth.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.authPasswordFile`

Path to a file containing the password for authentication.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/microsocks-password"
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.authUsername`

Optional username to use for authentication.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"alice"
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.disableLogging`

If true, microsocks will not log any messages to stdout/stderr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.execWrapper`

An optional command to prepend to the microsocks command (such as proxychains, or a VPN exclude command).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
''
  ''${pkgs.mullvad-vpn}/bin/mullvad-exclude
''
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.group`

Group microsocks runs as.

**Type:** `string`

**Default:**

```nix
"microsocks"
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.ip`

IP on which microsocks should listen. Defaults to 127.0.0.1 for security reasons.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.outgoingBindIp`

Specifies which ip outgoing connections are bound to

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.port`

Port on which microsocks should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1080
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)

## `services.microsocks.user`

User microsocks runs as.

**Type:** `string`

**Default:**

```nix
"microsocks"
```

**Declared in:** [nixos/modules/services/networking/microsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/microsocks.nix)
