---
title: "programs.texlive"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/texlive.html"
license: "MIT"
options: 4
---

# programs.texlive

## `programs.texlive.enable`

Whether to enable TeX Live.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/texlive.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/texlive.nix)

## `programs.texlive.package`

Resulting customized TeX Live package.

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/programs/texlive.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/texlive.nix)

## `programs.texlive.packageSet`

TeX Live package set to use.

**Type:** `unspecified value`

**Default:**

```nix
pkgs.texlive
```

**Declared in:** [home-manager/modules/programs/texlive.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/texlive.nix)

## `programs.texlive.extraPackages`

Extra packages available to TeX Live.

**Type:** `unspecified value`

**Default:**

```nix
"tpkgs: { inherit (tpkgs) collection-basic; }"
```

**Example:**

```nix
tpkgs: { inherit (tpkgs) collection-fontsrecommended algorithms; }
```

**Declared in:** [home-manager/modules/programs/texlive.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/texlive.nix)
