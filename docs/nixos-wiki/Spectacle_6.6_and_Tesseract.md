---
title: "Spectacle 6.6 and Tesseract"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Spectacle_6.6_and_Tesseract"
license: "MIT"
updated: "2026-07-08"
revision: 32834
---

# Spectacle 6.6 and Tesseract

***Context** : NixOS 26.05 / Plasma 6 / Spectacle 6.6.5*

An interesting new feature of **Spectacle 6.6** is that it can integrate **OCR** (Tesseract 5).

I spent some time figuring out how to do this. So, to save time for anyone who wants to enable this feature, here’s how I did it:

I added:

`(kdePackages.spectacle.override {`

`tesseractLanguages = [ "fra" "eng" "deu" "spa" ];`

`})`

to configuration.nix, and the “**Extract Text**” button finally appeared in Spectacle.

For now, Tesseract is still set to English; I’m looking for a solution.
