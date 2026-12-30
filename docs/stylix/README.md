---
title: "Stylix"
source: "stylix"
url: "https://github.com/nix-community/stylix/blob/2968f1adbf953d522a5eb2b2c463b887a8c048de/README.md"
license: "MIT"
---

# Stylix

## About

Stylix is a theming framework for [NixOS](https://nixos.org), [Home
Manager](https://nix-community.github.io/home-manager#ch-introduction),
[nix-darwin](https://github.com/nix-darwin/nix-darwin#readme), and
[Nix-on-Droid](https://github.com/nix-community/nix-on-droid) that applies
color schemes, wallpapers, and fonts to a wide range of applications.

Unlike color scheme utilities such as
[base16.nix](https://github.com/SenchoPens/base16.nix) or
[nix-colors](https://github.com/Misterio77/nix-colors), Stylix goes further by
applying themes to supported applications, following the "it just works"
philosophy.

## Resources

- [Documentation](https://nix-community.github.io/stylix)
- [GitHub Discussions](https://github.com/nix-community/stylix/discussions)
- [Matrix room](https://matrix.to/#/#stylix:danth.me)

## Example configurations

### GNOME 46

[GNOME 46](https://github.com/nix-community/stylix/blob/2968f1adbf953d522a5eb2b2c463b887a8c048de/gnome.png) Wallpapers by [Clay Banks](https://unsplash.com/photos/three-bicycles-parked-in-front-of-building-hwLAI5lRhdM) and [Derrick Cooper](https://unsplash.com/photos/brown-road-in-forest-during-daytime-L505cPnmIds).

Try a live demo of this dark theme by running:

```console
nix run github:nix-community/stylix#testbed:gnome:dark
```

### KDE Plasma 5

[KDE Plasma 5](https://github.com/nix-community/stylix/blob/2968f1adbf953d522a5eb2b2c463b887a8c048de/kde.png) Wallpapers by [Aniket Deole](https://unsplash.com/photos/mountain-surrounded-by-trees-under-cloudy-sky-T-tOgjWZ0fQ) and [Tom Gainor](https://unsplash.com/photos/landscape-photography-of-body-of-water-overlooking-mountain-range-ZqLeQDjY6fY).

Since KDE theming is still a work in progress, some manual steps may be required
to properly apply its theme.
