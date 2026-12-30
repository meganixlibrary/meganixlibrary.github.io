---
title: "Loops"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Loops"
license: "MIT"
updated: "2026-12-15"
revision: 35906
categories: ["Web Applications"]
---

# Loops

[Loops](https://joinloops.org) is a federated short video sharing platform.

## Setup

An instance of Loops can be enabled on the domain `loops.example.org` using following example.

```nixos
environment.etc."loops-secret.env".text = "APP_KEY=adKK9EcY8Hcj3PLU7rzG9rJ6KKTOtYfA";

services.loops-server = {
  enable = true;
  domain = "loops.example.org";
  nginx = {
    enableACME = true;
    forceSSL = true;
  };
  settings.AWS_DRIVER = "local";
  secretFile = "/etc/loops-secret.env";
};
```

Reference [Nginx](Nginx.md) page for instructions on how to configure SSL and ACME.

To create an administrator account that can also be used to log into Loops, run the following commands.

```bash
loops-manage create-admin-account
```

Access your running instance via <https://loops.example.org/login>
