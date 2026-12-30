---
title: "services.arbtt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.arbtt"
license: "MIT"
options: 4
---

# services.arbtt

## `services.arbtt.enable`

Whether to enable Arbtt statistics capture service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/arbtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/arbtt.nix)

## `services.arbtt.package`

The arbtt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.haskellPackages.arbtt
```

**Declared in:** [nixos/modules/services/monitoring/arbtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/arbtt.nix)

## `services.arbtt.logFile`

The log file for captured samples.

**Type:** `string`

**Default:**

```nix
"%h/.arbtt/capture.log"
```

**Example:**

```nix
"/home/username/.arbtt-capture.log"
```

**Declared in:** [nixos/modules/services/monitoring/arbtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/arbtt.nix)

## `services.arbtt.sampleRate`

The sampling interval in seconds.

**Type:** `signed integer`

**Default:**

```nix
60
```

**Example:**

```nix
120
```

**Declared in:** [nixos/modules/services/monitoring/arbtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/arbtt.nix)
