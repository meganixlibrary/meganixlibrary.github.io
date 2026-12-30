---
title: "Docbook Editor Configuration"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Docbook_Editor_Configuration"
license: "MIT"
updated: "2024-06-21"
revision: 13375
---

# Docbook Editor Configuration

> **This article or section is outdated.** This page may not see useful updates now that NixOS and Nixpkgs use markdown as the authoring format of the documentation.\
> The content may still be accurate.

## For Vim/Neovim

```nix
(pkgs.neovim.override {
   configure.packages.myplugins.start = with pkgs.vimPlugins; [
     vim-docbk
     vim-docbk-snippets
     syntastic
     UltiSnips
   ];
 })
```

## For Emacs

The following creates an Emacs with a custom module, which configures nXML for the NixOS / Nixpkgs docbook codebase:

```nix
let
  pkgs = import <nixpkgs> {};
  inherit (pkgs) emacsPackagesNg docbook5 writeText;

  schemas = writeText "schemas.xml" ''
    <locatingRules xmlns="http://thaiopensource.com/ns/locating-rules/1.0">
      <documentElement localName="section" typeId="DocBook"/>
      <documentElement localName="chapter" typeId="DocBook"/>
      <documentElement localName="article" typeId="DocBook"/>
      <documentElement localName="book" typeId="DocBook"/>
      <typeId id="DocBook" uri="${docbook5}/xml/rng/docbook/docbookxi.rnc" />
    </locatingRules>
  '';

in emacsPackagesNg.emacsWithPackages (epkgs: [
  (emacsPackagesNg.trivialBuild {
    pname = "nix-docbook-mode";
    version = "1970-01-01";
    src = writeText "default.el" ''
      (eval-after-load 'rng-loc
        '(add-to-list 'rng-schema-locating-files "${schemas}"))
    '';
  })
])
```

## For IntelliJ IDEA (Community and Ultimate)

First off, the feature set for XML and Docbook editing is the same in both versions. Here's a neat one-liner to start the Community edition

```console
nix-shell -p jetbrains.idea-community --run idea-community
```

Then, open the `doc/` or root folder of the `<nixpkgs>` project. (Opening a file directly will not allow browsing the directory structure within the IDE.

[Image: Docbook-intellij-open.png](https://wiki.nixos.org/wiki/File:Docbook-intellij-open.png)

### Adding the docbook schema

At the root of `<nixpkgs>`, run the following command. It will create a link to docbook, allowing (easier) use of the xsd files. The symlink can be updated instead of having to change the full store path in the editor. The second command will print the full path to the docbook xsd.

```console
$ nix-build -A docbook5 --out-link docbook
$ echo $PWD/docbook/share/xml/docbook-5.0/xsd/docbook.xsd
```

Open `manual.xml`. After a short while, IntelliJ IDEA will realise it does not know about the schema.

[Image: Docbook-intellij-schema-error.png](https://wiki.nixos.org/wiki/File:Docbook-intellij-schema-error.png)

Click on the red light bulb, then *Manually setup an external resource*.

[Image: Docbook-intellij-bulb-menu.png](https://wiki.nixos.org/wiki/File:Docbook-intellij-bulb-menu.png)

Paste in the full path to the `xsd` file.

[Image: Docbook-intellij-full-path.png](https://wiki.nixos.org/wiki/File:Docbook-intellij-full-path.png)

After this is done, IntelliJ will validate.

[Image: Docbook-intellij-mistake.png](https://wiki.nixos.org/wiki/File:Docbook-intellij-mistake.png)
