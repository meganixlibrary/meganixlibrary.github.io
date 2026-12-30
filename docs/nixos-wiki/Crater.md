---
title: "Crater"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Crater"
license: "MIT"
updated: "2024-04-24"
revision: 12414
categories: ["Server", "Web Applications"]
---

# Crater

[Crater](https://www.craterapp.com) is a web application for managing invoices, clients and payments.

## Installation

> **Note:** Parts of this instruction and module are not yet stable and will be available in the upcoming NixOS 23.05 release.

To setup Crater locally, this is the most minimal configuration to get started

`/etc/nixos/configuration.nix`
```nix
services.crater.enable = true;
```

After that Crater will be available at <http://localhost> . Complete the setup by choosing your default language and setting up your user profile.

## See also

- [Invoiceplane](Invoiceplane.md), alternative self-hosted invoicing application
