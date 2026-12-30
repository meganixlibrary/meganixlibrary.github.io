---
title: "services.quicktun"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.quicktun"
license: "MIT"
options: 13
---

# services.quicktun

## `services.quicktun`

QuickTun tunnels.

See <http://wiki.ucis.nl/QuickTun> for more information about available options.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.localAddress`

IP address or hostname of the local end.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.localPort`

Local UDP port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2998
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.privateKey`

Local secret key in hexadecimal form.

> **Warning:** This option is deprecated. Please use `services.quicktun.<name>.privateKeyFile` instead.

> **Note:** Not needed when `services.quicktun.<name>.protocol` is set to `raw`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.privateKeyFile`

Path to file containing local secret key in binary or hexadecimal form.

> **Note:** Not needed when `services.quicktun.<name>.protocol` is set to `raw`.

**Type:** `null or absolute path`

**Default:**

```nix
"null"
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.protocol`

Which protocol to use.

**Type:** `one of "raw", "nacl0", "nacltai", "salty"`

**Default:**

```nix
"nacltai"
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.publicKey`

Remote public key in hexadecimal form.

> **Note:** Not needed when `services.quicktun.<name>.protocol` is set to `raw`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.remoteAddress`

IP address or hostname of the remote end (use `0.0.0.0` for a floating/dynamic remote endpoint).

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"tunnel.example.com"
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.remoteFloat`

Whether to allow the remote address and port to change when properly encrypted packets are received.

**Type:** `integer between 0 and 1 (both inclusive) or boolean convertible to it`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.remotePort`

Remote UDP port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.quicktun.<name>.localPort
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.timeWindow`

Allowed time window for first received packet in seconds (positive number allows packets from history)

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.tunMode`

Whether to operate in tun (IP) or tap (Ethernet) mode.

**Type:** `integer between 0 and 1 (both inclusive) or boolean convertible to it`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)

## `services.quicktun.<name>.upScript`

Run specified command or script after the tunnel device has been opened.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/quicktun.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/quicktun.nix)
