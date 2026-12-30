---
title: "Wiki-js"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Wiki-js"
license: "MIT"
updated: "2024-05-28"
revision: 12980
categories: ["Server", "Cookbook", "Web Applications"]
aliases: ["Wikijs"]
---

# Wiki-js

[Wiki.js](https://js.wiki/) is a wiki engine running on Node.js.

## Cookbook

Most basic Nix to get Wiki-js running on port 3000:

```
 systemd.services.wiki-js = {
   requires = [ "postgresql.service" ];
   after    = [ "postgresql.service" ];
 };
 services.wiki-js = {
   enable = true;
   settings.db = {
     db  = "wiki-js";
     host = "/run/postgresql";
     type = "postgres";
     user = "wiki-js";
   };
 };
 services.postgresql = {
   enable = true;
   ensureDatabases = [ "wiki-js" ];
   ensureUsers = [{
     name = "wiki-js";
     ensureDBOwnership = true;
   }];
 };
```
