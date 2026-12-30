---
title: "Continuous Integration (CI)"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Continuous_Integration_(CI)"
license: "MIT"
updated: "2026-12-20"
revision: 36105
categories: ["Server", "Applications"]
aliases: ["CI"]
---

# Continuous Integration (CI)

Nix nicely integrates into your CI.

TODO: some general tips & tricks

## Avoid downloading already built results

`nix-build` will always ensure the built store path is put in the local store, be it by building or by downloading from a substituter. On CI, we often only want to check whether we can build the derivation, without using or running the output.

This can be achieved by using `--dry-run` to check whether the result would be fetched, and only building it it has to be built.

[nix-build-if-changed.py](https://gist.github.com/Profpatsch/fbbc9a0006e246076f11efca0387d293) implements this in a relatively straightforward (but naïve) Python script.

[nix-build-uncached](https://github.com/Mic92/nix-build-uncached/) implements it in a slightly more elaborate manner, and is available on nixpkgs (as the `nix-build-uncached` package).

## Caching built results

After building your project you might want to cache the results. The cache server could be a [Cachix](https://cachix.org/) cache, a self-hosted [Attic](https://github.com/zhaofengli/attic) cache or even your own nix machine.

[nix-fast-build](https://github.com/Mic92/nix-fast-build) uses `nix-eval-jobs` in parallel to speed-up the evaluation and building process. It's useful for building flakes that have multiple outputs. It also supports uploading to [Cachix](https://cachix.org/) and [Attic](https://github.com/zhaofengli/attic).

You can also use `nix-copy-closure` to directly upload to a remote /nix/store through a SSH connection. As it's already built in Nix, It's the simplest way to cache the results. Albeit, in my experience it's slower.\[citation needed\]

## Instructions for specific CI Providers

### Travis CI

See [Nix_on_Travis](Nix_on_Travis.md) article

### GitHub Actions

See [install-nix-action](https://github.com/cachix/install-nix-action) to install nix in Linux/macOS actions. There is also [one action](https://github.com/cachix/cachix-action) to setup [cachix](https://cachix.org/), a hosted binary cache.

[Test Your Apps and Services with GitHub Actions Quickly and for Free, a Nixcademy tutorial](https://nixcademy.com/posts/nixos-integration-test-on-github/)

#### Self-hosted runners

NixOS has a few unofficial modules for running self-hosted GitHub runners. see [srvos](https://nix-community.github.io/srvos/github_actions_runner), [juspay/github-nix-ci](https://github.com/juspay/github-nix-ci)

### Build kite

See the [Buildkite](Buildkite.md) article

### Drone

There is no official NixOS module however both drone and drone-cli are packaged in nixpkgs.

Mic92 has the following [custom module](https://github.com/Mic92/dotfiles/blob/master/nixos/eve/modules/drone/) in his repository. An example public project can be found in [cntr](https://github.com/Mic92/cntr/blob/e1b58463d55567bd795d1f3cfb4c6784f57c895a/.drone.yml) and this project for an example using flakes [Mic92's dotfiles](https://github.com/Mic92/dotfiles/blob/05daca459d96557eeeb72196258e6bffc73c1360/.drone.yml).

### Jenkins

[Jenkins](Jenkins.md)

### Gitlab

NixOS has a module for [Gitlab runner](Gitlab_runner.md)

### Gradient

[Gradient](https://github.com/wavelens/gradient) is a modern open-source nix CI system, that also provides a free [managed instance](https://public.gradient.ci) with cache. It integrates with GitHub Actions or own supplied compute. It works with [flakes](Flakes.md) and channels, provides great UI with fine-grained access-controls and has a built-in cache.

### Sourcehut

[Sourcehut](https://sourcehut.org) provides [an official NixOS image](https://man.sr.ht/builds.sr.ht/compatibility.md#nixos)
