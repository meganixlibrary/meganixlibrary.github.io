---
title: "Elk"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Elk"
license: "MIT"
updated: "2026-10-04"
revision: 34856
categories: ["Web Applications"]
---

# Elk

[Elk](https://github.com/elk-zone/elk) is a modern web client for Mastodon.

## Setup

> **Warning:** The Elk module is not yet upstream and will be available in the upcoming NixOS 26.11 release.

To enable Elk, add following part to your system configuration.

```nix
services.elk.enable = true;
```

After that Elk will be reachable at <http://localhost:3000> .

## Configuration

Lock Elk instance to a specific public Mastodon server.

```nix
elk = {
  settings = {
    NUXT_PUBLIC_DEFAULT_SERVER = "gotosocial.project-insanity.org";
    NUXT_PUBLIC_SINGLE_INSTANCE = "true";
  };
};
```
