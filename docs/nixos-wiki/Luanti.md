---
title: "Luanti"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Luanti"
license: "MIT"
updated: "2026-09-28"
revision: 34813
categories: ["Server", "Applications", "Gaming"]
aliases: ["Minetest Server"]
---

# Luanti

[Luanti](https://www.luanti.org/) (formerly Minetest) is an open-source voxel-based game engine focused on modding.

## Minetest server

Below is a basic configuration that will host a Minetest server on port 30000:

```nix
{
 services.minetest-server = {
   enable = true;
   port = 30000;
 };
}
```

With this configuration, a user named `minetest` will be created, along with its home folder `/var/lib/minetest`. All default Minetest configuration and world files are stored in `/var/lib/minetest/.minetest`.

The Minetest service will be started after running nixos-rebuild. It can be controlled using systemctl:

```nix
systemctl start minetest-server.service
systemctl stop minetest-server.service
```

Additional options can be found in the NixOS options [search](https://search.nixos.org/options?channel=unstable&query=minetest&type=options)
