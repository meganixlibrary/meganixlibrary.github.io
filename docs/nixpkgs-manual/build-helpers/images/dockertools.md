---
title: "pkgs.dockerTools"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-pkgs-dockerTools"
license: "MIT"
---

# pkgs.dockerTools

`pkgs.dockerTools` is a set of functions for creating and manipulating Docker images according to the [Docker Image Specification v1.3.1](https://github.com/moby/docker-image-spec/blob/v1.3.1/spec.md). Docker itself is not used to perform any of the operations done by these functions.

## Parts of this page

- [buildImage](dockertools/buildimage.md)
- [buildLayeredImage](dockertools/buildlayeredimage.md)
- [streamLayeredImage](dockertools/streamlayeredimage.md)
- [pullImage](dockertools/pullimage.md)
- [exportImage](dockertools/exportimage.md)
- [Environment Helpers](dockertools/environment-helpers.md)
- [buildNixShellImage](dockertools/buildnixshellimage.md)
- [streamNixShellImage](dockertools/streamnixshellimage.md)
