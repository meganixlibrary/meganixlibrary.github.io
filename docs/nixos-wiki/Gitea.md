---
title: "Gitea"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Gitea"
license: "MIT"
updated: "2026-01-20"
revision: 29498
categories: ["Server", "Web Applications"]
---

# Gitea

[Gitea](https://www.gitea.com) is a web app, Git development repository and project manager.

## Installation

To setup Gitea locally, this is the most minimal configuration to get started. Find additional configuration options under [services.gitea](https://search.nixos.org/options?&query=services.gitea).

`/etc/nixos/configuration.nix`
```nix
services.gitea = {
  enable = true;
  database.type = "mysql";
  #settings.service.DISABLE_REGISTRATION = true;
};
```

After that, the web frontend will be available at <http://localhost:3000>

## See also

- [Gitlab](Gitlab.md), a web application offers git repository management, code reviews, issue tracking, activity feeds and wikis.
- [Forgejo](Forgejo.md), a web application offers Git development repositories and project management. Community fork of Gitea.
