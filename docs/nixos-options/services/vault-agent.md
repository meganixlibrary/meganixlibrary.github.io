---
title: "services.vault-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vault-agent"
license: "MIT"
options: 7
---

# services.vault-agent

## `services.vault-agent.instances`

Attribute set of vault-agent instances. Creates independent `vault-agent-${name}.service` systemd units for each instance defined here.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.vault-agent.instances.<name>.enable`

Whether to enable this vault-agent instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.vault-agent.instances.<name>.package`

The vault package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vault
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.vault-agent.instances.<name>.group`

Group under which this instance runs.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.vault-agent.instances.<name>.settings`

Free-form settings written directly to the `config.json` file. Refer to <https://developer.hashicorp.com/vault/docs/agent#configuration-file-options> for supported values.

> **Note:** Resulting format is JSON not HCL. Refer to <https://www.hcl2json.com/> if you are unsure how to convert HCL options to JSON.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.vault-agent.instances.<name>.settings.pid_file`

Path to use for the pid file.

**Type:** `string`

**Default:**

```nix
"/run/vault-agent/‹name›.pid"
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.vault-agent.instances.<name>.user`

User under which this instance runs.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)
