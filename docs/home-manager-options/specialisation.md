---
title: "specialisation"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/specialisation.html"
license: "MIT"
options: 2
---

# specialisation

## `specialisation`

A set of named specialized configurations. These can be used to extend your base configuration with additional settings. For example, you can have specialisations named "light" and "dark" that apply light and dark color theme configurations.

> **Note:** This is an experimental option for now and you therefore have to activate the specialisation by looking up and running the activation script yourself. Running the activation script will create a new Home Manager generation.

For example, to activate the "dark" specialisation, you can first look up your current Home Manager generation by running

```console
$ home-manager generations | head -1
2022-05-02 22:49 : id 1758 -> /nix/store/jy…ac-home-manager-generation
```

then run

```console
$ /nix/store/jy…ac-home-manager-generation/specialisation/dark/activate
Starting Home Manager activation
…
```

> **Warning:** Since this option is experimental, the activation process may change in backwards incompatible ways.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/misc/specialisation.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/specialisation.nix)

## `specialisation.<name>.configuration`

Arbitrary Home Manager configuration settings.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/misc/specialisation.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/specialisation.nix)
