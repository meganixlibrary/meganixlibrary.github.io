---
title: "Profiles"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#ch-profiles"
license: "MIT"
---

# Profiles

In some cases, it may be desirable to take advantage of commonly-used, predefined configurations provided by nixpkgs, but different from those that come as default. This is a role fulfilled by NixOS's Profiles, which come as files living in `<nixpkgs/nixos/modules/profiles>`. That is to say, expected usage is to add them to the imports list of your `/etc/configuration.nix` as such:

```nix
{ imports = [ <nixpkgs/nixos/modules/profiles/profile-name.nix> ]; }
```

Even if some of these profiles seem only useful in the context of install media, many are actually intended to be used in real installs.

What follows is a brief explanation of the purpose and use-case for each profile. Detailing each option configured by each one is out of scope.

## Contents

- [All Hardware](profiles/all-hardware.md)
- [Base](profiles/base.md)
- [Clone Config](profiles/clone-config.md)
- [Demo](profiles/demo.md)
- [Docker Container](profiles/docker-container.md)
- [Graphical](profiles/graphical.md)
- [Headless](profiles/headless.md)
- [Installation Device](profiles/installation-device.md)
- [Perlless](profiles/perlless.md)
- [Minimal](profiles/minimal.md)
- [QEMU Guest](profiles/qemu-guest.md)
