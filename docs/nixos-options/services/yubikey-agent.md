---
title: "services.yubikey-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.yubikey-agent"
license: "MIT"
options: 2
---

# services.yubikey-agent

## `services.yubikey-agent.enable`

Whether to start yubikey-agent when you log in. Also sets SSH_AUTH_SOCK to point at yubikey-agent.

Note that yubikey-agent will use whatever pinentry is specified in programs.gnupg.agent.pinentryPackage.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/yubikey-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/yubikey-agent.nix)

## `services.yubikey-agent.package`

The yubikey-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yubikey-agent
```

**Declared in:** [nixos/modules/services/security/yubikey-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/yubikey-agent.nix)
