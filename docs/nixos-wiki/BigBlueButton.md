---
title: "BigBlueButton"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/BigBlueButton"
license: "MIT"
updated: "2026-12-15"
revision: 35905
categories: ["Web Applications"]
aliases: ["Greenlight"]
---

# BigBlueButton

[BigBlueButton](https://bigbluebutton.org) is an open source virtual classroom software.

## Setup

The BigBlueButton server itself [hasn't been packaged yet](https://github.com/ngi-nix/projects/issues/36#issuecomment-5211192339) for NixOS. Meanwhile it is possible to use the standalone web frontend [Greenlight](https://docs.bigbluebutton.org/greenlight/v3/install/), which can be used to manage rooms and connect to other BigBlueButton servers.

To enable the Greenlight web frontend for the domain `example.org`, add following confguration.

```bash
services.greenlight = {
  enable = true;
  settings.URL_HOST = "example.org";
};
```

Create an admin account with following command.

```bash
greenlight-rake admin:create['name','email','password']
```

Reference [Nginx](Nginx.md) page for instructions on how to configure SSL and ACME. Access the web app via <https://example.org>.
