---
title: "Pixelfed"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Pixelfed"
license: "MIT"
updated: "2026-08-07"
revision: 34279
categories: ["Web Applications"]
---

# Pixelfed

[Pixelfed](https://pixelfed.org/) is a free and ethical photo sharing platform, powered by ActivityPub federation.

## Setup

An instance of Pixelfed can be enabled on the domain `pics.example.org` using following example.

```nixos
environment.etc."pixelfed-secret.env".text = "APP_KEY=adKK9EcY8Hcj3PLU7rzG9rJ6KKTOtYfA";

services.pixelfed = {
  enable = true;
  domain = "pics.example.org";
  nginx = {
    enableACME = true;
    forceSSL = true;
  };
  secretFile = "/etc/pixelfed-secret.env";
};
```

Reference [Nginx](Nginx.md) page for instructions on how to configure SSL and ACME.

To create an administrator account that can also be used to log into Pixelfed, run the following commands.

```bash
pixelfed-manage user:create --name=test --username=test --email=test@test.com --password=test
pixelfed-manage user:admin test
```
