---
title: "Matter Server"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Matter_Server"
license: "MIT"
updated: "2026-11-07"
revision: 35347
---

# Matter Server

you can enable the matter server with the following configuration

```nixos
services.matterjs-server = {
  enable = true;
  extraArgs = [
    # "--vendorid=4939" # Home Assistant's vendor ID, if you're switching from deprecated services.matter-server
  ];
};
```
