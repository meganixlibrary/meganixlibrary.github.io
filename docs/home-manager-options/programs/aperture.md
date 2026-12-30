---
title: "programs.aperture"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aperture.html"
license: "MIT"
options: 3
---

# programs.aperture

## `programs.aperture.enable`

Whether to enable aperture.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aperture.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aperture.nix)

## `programs.aperture.package`

The aperture package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.aperture
```

**Declared in:** [home-manager/modules/programs/aperture.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aperture.nix)

## `programs.aperture.settings`

Configuration settings for aperture. All the available options can be found here: <https://github.com/lightninglabs/aperture/blob/master/sample-conf.yaml>

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autocert = false;
  debuglevel = "debug";
  listenaddr = "localhost:8081";
  servername = "aperture.example.com";
  servestatic = false;
  staticroot = "./static";
}
```

**Declared in:** [home-manager/modules/programs/aperture.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aperture.nix)
