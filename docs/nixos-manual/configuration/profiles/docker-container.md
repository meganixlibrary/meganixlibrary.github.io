---
title: "Docker Container"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-profile-docker-container"
license: "MIT"
---

# Docker Container

This is the profile from which the Docker images are generated. It prepares a working system by importing the [Minimal](minimal.md) and [Clone Config](clone-config.md) profiles, and setting appropriate configuration options that are useful inside a container context, like [`boot.isContainer`](../../../nixos-options/boot.md#bootiscontainer).
