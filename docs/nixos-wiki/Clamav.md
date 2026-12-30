---
title: "Clamav"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Clamav"
license: "MIT"
updated: "2025-05-07"
revision: 21377
categories: ["Applications"]
---

# Clamav

[Clamav](https://search.nixos.org/packages?show=clamav&type=packages) is an antivirus engine designed for detecting Trojans, viruses, malware and other malicious threats.

In order to install it:

```nix
environment.systemPackages = [
  pkgs.clamav
];
services.clamav.daemon.enable = true;

services.clamav.updater.enable = true;
```
