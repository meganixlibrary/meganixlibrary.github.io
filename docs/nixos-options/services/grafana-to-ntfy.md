---
title: "services.grafana-to-ntfy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.grafana-to-ntfy"
license: "MIT"
options: 10
---

# services.grafana-to-ntfy

## `services.grafana-to-ntfy.enable`

Whether to enable grafana-to-ntfy, a Grafana/Alertmanager to ntfy.sh bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.package`

The grafana-to-ntfy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.grafana-to-ntfy
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.settings.address`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.settings.bauthPass`

Path to the password file for Basic Auth on incoming webhook requests. When set together with `bauthUser`, incoming requests require Basic Auth. When both are null, the endpoint is open (unauthenticated).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/grafana-to-ntfy-bauth-pass"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.settings.bauthUser`

The user for Basic Auth on incoming webhook requests from Grafana or Alertmanager. When set together with `bauthPass`, incoming requests require Basic Auth. When both are null, the endpoint is open (unauthenticated).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"admin"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.settings.markdown`

Enable Markdown formatting in ntfy notifications. Sets the X-Markdown header.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.settings.ntfyBAuthPass`

The path to the password for the specified ntfy-sh user. Setting this option is required when using a ntfy-sh instance with access control enabled.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/grafana-to-ntfy-ntfy-pass"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.settings.ntfyBAuthUser`

The ntfy-sh user to use for authenticating with the ntfy-sh instance. Setting this option is required when using a ntfy-sh instance with access control enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"grafana"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.settings.ntfyUrl`

The URL to the ntfy-sh topic.

**Type:** `string`

**Example:**

```nix
"https://push.example.com/grafana"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)

## `services.grafana-to-ntfy.settings.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/monitoring/grafana-to-ntfy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-to-ntfy.nix)
