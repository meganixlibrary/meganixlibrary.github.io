---
title: "services.gs1200-exporter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gs1200-exporter"
license: "MIT"
options: 7
---

# services.gs1200-exporter

## `services.gs1200-exporter.enable`

Whether to enable gs1200-exporter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/gs1200-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gs1200-exporter.nix)

## `services.gs1200-exporter.address`

IP address or hostname of the GS1200 switch.

**Type:** `string`

**Example:**

```nix
"192.168.1.3"
```

**Declared in:** [nixos/modules/services/monitoring/gs1200-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gs1200-exporter.nix)

## `services.gs1200-exporter.debug`

Enable debug logging. Logs are accessible via journalctl -u gs1200-exporter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/gs1200-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gs1200-exporter.nix)

## `services.gs1200-exporter.json`

Output logs in JSON format. Logs are accessible via journalctl -u gs1200-exporter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/gs1200-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gs1200-exporter.nix)

## `services.gs1200-exporter.passwordFile`

Path to a file containing the password to log in to the GS1200 web interface. This is the recommended option as it avoids storing the password in the Nix store. Compatible with sops-nix and agenix.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/gs1200-password"
```

**Declared in:** [nixos/modules/services/monitoring/gs1200-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gs1200-exporter.nix)

## `services.gs1200-exporter.port`

Port on which to expose Prometheus metrics.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9934
```

**Declared in:** [nixos/modules/services/monitoring/gs1200-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gs1200-exporter.nix)

## `services.gs1200-exporter.verbose`

Enable verbose logging. Logs are accessible via journalctl -u gs1200-exporter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/gs1200-exporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gs1200-exporter.nix)
