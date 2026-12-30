---
title: "services.mtr-exporter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mtr-exporter"
license: "MIT"
options: 11
---

# services.mtr-exporter

## `services.mtr-exporter.enable`

Whether to enable a Prometheus exporter for MTR.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.package`

The mtr-exporter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mtr-exporter
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.address`

Listen address for MTR exporter.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.extraFlags`

Extra command line options to pass to MTR exporter.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-flag.deprecatedMetrics"
]
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.jobs`

List of MTR jobs. Will be added to /etc/mtr-exporter.conf

**Type:** `non-empty (list of (submodule))`

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.jobs.*.address`

Target address for MTR client.

**Type:** `string`

**Example:**

```nix
"host.example.org:1234"
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.jobs.*.flags`

Additional flags to pass to MTR.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-G1"
]
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.jobs.*.name`

Name of ICMP pinging job.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.jobs.*.schedule`

Schedule of MTR checks. Also accepts Cron format.

**Type:** `string`

**Default:**

```nix
"@every 60s"
```

**Example:**

```nix
"@hourly"
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.mtrPackage`

The mtr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mtr
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)

## `services.mtr-exporter.port`

Listen port for MTR exporter.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/networking/mtr-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtr-exporter.nix)
