---
title: "Cypress"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Cypress"
license: "MIT"
updated: "2024-06-25"
revision: 13535
categories: ["Development"]
---

# Cypress

[Cypress](https://www.cypress.io/) is a frontend testing framework for web applications.

## NixOS

You cannot use Cypress directly with npm while running on [NixOS](NixOS.md).[^1] You can either run it with `steam-run` or use the `cypress` package.

For example, put this `shell.nix` in the directory with your Cypress tests:

```nix
{ pkgs ? import <nixpkgs> {} }:
  pkgs.mkShell {
    packages = with pkgs; [
      nodejs
      cypress
    ];
}
```

You can then run `nix-shell --run "Cypress"` to open the Cypress UI and select your project.

## References

[^1]: <https://github.com/cypress-io/cypress/issues/3530>
