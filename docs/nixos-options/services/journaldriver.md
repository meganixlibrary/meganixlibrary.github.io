---
title: "services.journaldriver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.journaldriver"
license: "MIT"
options: 6
---

# services.journaldriver

## `services.journaldriver.enable`

Whether to enable journaldriver to forward journald logs to Stackdriver Logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/journaldriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journaldriver.nix)

## `services.journaldriver.applicationCredentials`

Path to the service account private key (in JSON-format) used to forward log entries to Stackdriver Logging on non-GCP instances.

This option is required on non-GCP machines, but should not be set on GCP instances.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/logging/journaldriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journaldriver.nix)

## `services.journaldriver.googleCloudProject`

Configures the name of the Google Cloud project to which to forward journald logs.

This option is required on non-GCP machines, but should not be set on GCP instances.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/logging/journaldriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journaldriver.nix)

## `services.journaldriver.logLevel`

Log level at which journaldriver logs its own output.

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/logging/journaldriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journaldriver.nix)

## `services.journaldriver.logName`

Configures the name of the target log in Stackdriver Logging. This option can be set to, for example, the hostname of a machine to improve the user experience in the logging overview.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/logging/journaldriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journaldriver.nix)

## `services.journaldriver.logStream`

Configures the name of the Stackdriver Logging log stream into which to write journald entries.

This option is required on non-GCP machines, but should not be set on GCP instances.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/logging/journaldriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/journaldriver.nix)
