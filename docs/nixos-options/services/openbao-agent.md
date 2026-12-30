---
title: "services.openbao-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openbao-agent"
license: "MIT"
options: 7
---

# services.openbao-agent

## `services.openbao-agent.instances`

Attribute set of openbao-agent instances. Creates independent `openbao-agent-${name}.service` systemd units for each instance defined here.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.openbao-agent.instances.<name>.enable`

Whether to enable this openbao-agent instance.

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

## `services.openbao-agent.instances.<name>.package`

The openbao package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openbao
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.openbao-agent.instances.<name>.group`

Group under which this instance runs.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.openbao-agent.instances.<name>.settings`

Free-form settings written directly to the `config.json` file. Refer to <https://openbao.org/docs/agent-and-proxy/agent/> for supported values.

> **Note:** Resulting format is JSON not HCL. Refer to <https://www.hcl2json.com/> if you are unsure how to convert HCL options to JSON.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.openbao-agent.instances.<name>.settings.pid_file`

Path to use for the pid file.

**Type:** `string`

**Default:**

```nix
"/run/openbao-agent/‹name›.pid"
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)

## `services.openbao-agent.instances.<name>.user`

User under which this instance runs.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/security/vault-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/vault-agent.nix)
