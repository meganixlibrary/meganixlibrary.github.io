---
title: "Calibre"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Calibre"
license: "MIT"
updated: "2026-05-02"
revision: 31224
categories: ["Applications"]
---

# Calibre

[Calibre](https://calibre-ebook.com/) is program to view, edit, convert, and print ebooks.

## Installation

Calibre is available in [nixpkgs](Nixpkgs.md) as [`calibre`](https://search.nixos.org/packages?show=calibre).

### NixOS

Add the package to your NixOS configuration, in [`environment.systemPackages`](https://search.nixos.org/options?show=environment.systemPackages):

```nix
environment.systemPackages = with pkgs; [
  calibre
];
```

### Home Manager

Add the package to your [`home.packages`](https://home-manager-options.extranix.com/?release=master&query=home.packages):

```nix
home.packages = with pkgs; [
  calibre
];
```

## Extras

### Connecting USB devices

To connect devices via USB, you might have to add the following to your NixOS configuration:

```nix
services.udisks2 = {
    enable = true;
    mountOnMedia = true;
};
```

### Opening `.cbr` files

`.cbr` files are comic book archives in the [RAR](https://en.wikipedia.org/wiki/RAR_%28file_format%29) archive format.

If you want to open `.cbr` files, replace `calibre` with the following in your NixOS or Home Manager configuration:

```nix
(calibre.override {
  unrarSupport = true;
})
```

> **Note:** `calibre` requires [`unrar`](https://search.nixos.org/packages?show=unrar) to open .cbr files, which is an unfree package. This also causes `calibre` to be marked as unfree. If you are using [`allowUnfreePredicate`](https://nixos.org/manual/nixpkgs/unstable/#sec-allow-unfree) you will need to ensure that your configurations permit all of them.
>
> For example, you can add this snippet to your NixOS configuration to allow `calibre` and `unrar`.
>
> ```nix
> nixpkgs.config.allowUnfreePredicate = pkg: builtins.elem (lib.getName pkg) [
>   "calibre"
>   "unrar"
> ];
> ```

## See also

- [Calibre on Wikipedia](https://en.wikipedia.org/wiki/Calibre_%28software%29)
