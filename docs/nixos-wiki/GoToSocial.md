---
title: "GoToSocial"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/GoToSocial"
license: "MIT"
updated: "2026-08-03"
revision: 34207
categories: ["ActivityPub", "Web Applications", "Server", "NixOS Manual"]
---

# GoToSocial

[GoToSocial](https://gotosocial.org/) is an ActivityPub social network server.

## Setup

Minimal configuration example.

```nix
services.gotosocial = {
  enable = true;
  setupPostgresqlDB = true;
  settings = {
    application-name = "My GoToSocial";
    host = "gotosocial.example.com";
    protocol = "https";
    bind-address = "127.0.0.1";
    port = 8080;
  };
};
```

## Usage

To create users, following utility and commands can be used.

```bash
sudo gotosocial-admin account create --username <nickname> --email <email> --password <password>
sudo gotosocial-admin account confirm --username <nickname>
```

Promote a specific user to an administrator.

```bash
sudo gotosocial-admin account promote --username <nickname>
```

## See also

- Upstream documentation in the [NixOS manual](https://nixos.org/manual/nixos/stable/#module-services-gotosocial).
- Blog post describing how to migrate from Mastodon to GoToSocial <https://fedihost.co/blog/slug/migrating-to-gotosocial-from-mastodon>
