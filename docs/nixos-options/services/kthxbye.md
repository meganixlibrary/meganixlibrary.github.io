---
title: "services.kthxbye"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kthxbye"
license: "MIT"
options: 14
---

# services.kthxbye

## `services.kthxbye.enable`

Whether to enable kthxbye alert acknowledgement management daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.package`

The kthxbye package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kthxbye
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.alertmanager.timeout`

Alertmanager request timeout duration in the [time.Duration](https://pkg.go.dev/time#ParseDuration) format.

**Type:** `string`

**Default:**

```nix
"1m0s"
```

**Example:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.alertmanager.uri`

Alertmanager URI to use.

**Type:** `string`

**Default:**

```nix
"http://localhost:9093"
```

**Example:**

```nix
"https://alertmanager.example.com"
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.extendBy`

Extend silences by adding DURATION seconds.

DURATION should be provided in the [time.Duration](https://pkg.go.dev/time#ParseDuration) format.

**Type:** `string`

**Default:**

```nix
"15m0s"
```

**Example:**

```nix
"6h0m0s"
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.extendIfExpiringIn`

Extend silences that are about to expire in the next DURATION seconds.

DURATION should be provided in the [time.Duration](https://pkg.go.dev/time#ParseDuration) format.

**Type:** `string`

**Default:**

```nix
"5m0s"
```

**Example:**

```nix
"1m0s"
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.extendWithPrefix`

Extend silences with comment starting with PREFIX string.

**Type:** `string`

**Default:**

```nix
"ACK!"
```

**Example:**

```nix
"!perma-silence"
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.extraOptions`

Extra command line options.

Documentation can be found [here](https://github.com/prymitive/kthxbye/blob/main/README.md).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-extend-with-prefix 'ACK!'"
];
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.interval`

Silence check interval duration in the [time.Duration](https://pkg.go.dev/time#ParseDuration) format.

**Type:** `string`

**Default:**

```nix
"45s"
```

**Example:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.listenAddress`

The address to listen on for HTTP requests.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.logJSON`

Format logged messages as JSON.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.maxDuration`

Maximum duration of a silence, it won't be extended anymore after reaching it.

Duration should be provided in the [time.Duration](https://pkg.go.dev/time#ParseDuration) format.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"30d"
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.openFirewall`

Whether to open ports in the firewall needed for the daemon to function.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)

## `services.kthxbye.port`

The port to listen on for HTTP requests.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/monitoring/kthxbye.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kthxbye.nix)
