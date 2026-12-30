---
title: "Kakoune"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-kakoune"
license: "MIT"
---

# Kakoune

Kakoune can be built to autoload plugins:

```nix
(kakoune.override { plugins = with pkgs.kakounePlugins; [ parinfer-rust ]; })
```
