---
title: "services.orbit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.orbit"
license: "MIT"
options: 16
---

# services.orbit

## `services.orbit.enable`

Enable the Fleet Orbit agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
# Use an enrollment secret from a plaintext file managed outside the Nix store.
{
  services.orbit = {
    enable = true;
    fleetUrl = "https://fleet.example.com";
    enrollSecretPath = "/etc/fleet/enroll-secret";

    desktop.enable = true;
  };
}

# Use an enrollment secret from sops-nix.
{ config, ... }:
{
  sops.secrets.fleet-orbit-enroll-secret = { };

  services.orbit = {
    enable = true;
    fleetUrl = "https://fleet.example.com";
    enrollSecretPath = config.sops.secrets.fleet-orbit-enroll-secret.path;

    desktop.enable = true;
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.enableScripts`

Enable Fleet script execution.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.debug`

Enable debug logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.desktop.enable`

Whether to enable Fleet Desktop tray application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.desktop.package`

The fleet-desktop package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fleet-desktop
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.desktop.alternativeBrowserHost`

Alternative host to use for Fleet Desktop browser URLs. This can be required when Fleet uses TLS client authentication.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fleet-browser.example.com"
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.devMode`

Run Orbit in development mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.endUserEmail`

End-user email to pass to Orbit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"user@example.com"
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.enrollSecretPath`

Path to a file containing the enroll secret for authenticating to the Fleet server. This should point to a secret outside the Nix store, for example a sops-nix or agenix secret path.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/fleet-enroll-secret"
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.fleetCertificate`

Path to the Fleet server certificate chain.

**Type:** `absolute path`

**Default:**

```nix
"${pkgs.cacert}/etc/ssl/certs/ca-bundle.crt"
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.fleetManagedHostIdentityCertificate`

Configure Orbit to use Fleet-managed host identity certificates. This requires a Fleet Enterprise Edition subscription.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.fleetUrl`

The base URL of the Fleet server.

**Type:** `string`

**Example:**

```nix
"https://fleet.example.com"
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.hostIdentifier`

Host identifier mode to use when Orbit and osquery enroll to Fleet.

**Type:** `null or one of "uuid", "instance"`

**Default:**

```nix
null
```

**Example:**

```nix
"uuid"
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.insecure`

Disable TLS certificate verification.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.orbitPackage`

The fleet-orbit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fleet-orbit
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)

## `services.orbit.osqueryPackage`

The osquery package to use.

**Type:** `package`

**Default:**

```nix
pkgs.osquery
```

**Declared in:** [nixos/modules/services/monitoring/orbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/orbit.nix)
