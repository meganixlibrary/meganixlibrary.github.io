---
title: "services.paretosecurity"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.paretosecurity"
license: "MIT"
options: 5
---

# services.paretosecurity

## `services.paretosecurity.enable`

Whether to enable [ParetoSecurity](https://paretosecurity.com) [agent](https://github.com/ParetoSecurity/agent) and its root helper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/paretosecurity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/paretosecurity.nix)

## `services.paretosecurity.package`

The paretosecurity package to use.

**Type:** `package`

**Default:**

```nix
pkgs.paretosecurity
```

**Declared in:** [nixos/modules/services/security/paretosecurity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/paretosecurity.nix)

## `services.paretosecurity.trayIcon`

Set to false to disable the tray icon and run as a CLI tool only.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/paretosecurity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/paretosecurity.nix)

## `services.paretosecurity.users`

Per-user Pareto Security configuration.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/paretosecurity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/paretosecurity.nix)

## `services.paretosecurity.users.<name>.inviteId`

A unique ID that links the agent to Pareto Cloud. Get it from the Join Team page on `https://cloud.paretosecurity.com/team/join/xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`. In Step 2, under Linux tab, enter your email then copy it from the generated command.

**Type:** `string`

**Example:**

```nix
"xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
```

**Declared in:** [nixos/modules/services/security/paretosecurity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/paretosecurity.nix)
