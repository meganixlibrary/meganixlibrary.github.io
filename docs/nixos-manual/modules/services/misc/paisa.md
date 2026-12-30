---
title: "Paisa"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#module-services-paisa"
license: "MIT"
---

# Paisa

*Source:* `modules/services/misc/paisa.nix`

*Upstream documentation:* <https://paisa.fyi/>

[Paisa](https://github.com/ananthakumaran/paisa) is a personal finance manager built on top of the ledger plain-text-accounting tool.

## Usage

Paisa needs to have one of the following cli tools available in the PATH at runtime:

- ledger
- hledger
- beancount

All of these are available from nixpkgs. Currently, it is not possible to configure this in the module, but you can e.g. use systemd to give the unit access to the command at runtime.

```nix
{ systemd.services.paisa.path = [ pkgs.hledger ]; }
```

> **Note:** Paisa needs to be configured to use the correct cli tool. This is possible in the web interface (make sure to enable [`services.paisa.mutableSettings`](../../../../nixos-options/services/paisa.md#servicespaisamutablesettings) if you want to persist these settings between service restarts), or in [`services.paisa.settings`](../../../../nixos-options/services/paisa.md#servicespaisasettings).
