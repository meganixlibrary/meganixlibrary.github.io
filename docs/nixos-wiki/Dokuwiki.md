---
title: "Dokuwiki"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Dokuwiki"
license: "MIT"
updated: "2026-10-23"
revision: 35183
categories: ["PHP", "Server", "Web Applications"]
---

# Dokuwiki

[DokuWiki](https://www.dokuwiki.org) is a web application and simple Wiki software for creating documentation and editable pages in markdown language. Compared to other Wikis, it is more minimal and only depends on PHP and file access without any need for databases. It stores all information in plain text files to be available even without the DokuWiki software (e.g. to read directly from backup).

## Installation

To setup DokuWiki locally, this is the most minimal configuration to get started

`/etc/nixos/configuration.nix`
```nix
services.dokuwiki.sites."localhost" = {
  enable = true;
  settings.title = "My Wiki";
};
```

After that DokuWiki will be available at <http://localhost> .

## Configuration

Besides several options which are exposed by the DokuWiki module in NixOS, you can also use `settings` option to add custom options to your DokuWiki configuration. See the [upstream documentation](https://www.dokuwiki.org/config) for available options.

### Templates

Unfortunately no templates are packaged yet in nixpkgs. It is possible to manually package a template, for example from the [official template repository](https://www.dokuwiki.org/template), and include it in your Dokuwiki instance. In the following example the template [mindthedark](https://www.dokuwiki.org/template:mindthedark) is packaged and enabled

```
let

  dokuwiki-template-mindthedark = pkgs.stdenv.mkDerivation (finalAttrs {
    name = "mindthedark";
    version = "2026-07-25";
    src = pkgs.fetchFromGitHub {
      owner = "MrReSc";
      repo = "MindTheDark";
      tag = finalAttrs.version;
      hash = "sha256-O9mTKMT++vSTSvtXotMQZlb/L/41nKQkTFnXW7bZ+0E=";
    };
    installPhase = "mkdir -p $out; cp -R * $out/";
  });

in {
  services.dokuwiki.sites."localhost" = {
    templates = [ dokuwiki-template-mindthedark ];
    settings = {
      template = "mindthedark";
      tpl.mindthedark.autoDark = true;
    };
  };
};
```

Please note that you'll have to manually update the tempalte source and checksum in case there's a new version.

### Plugins

The following example packages the [edittable plugin](https://www.dokuwiki.org/plugin:edittable)

`/etc/nixos/configuration.nix`
```nix
let

  dokuwiki-plugin-edittable = pkgs.stdenv.mkDerivation {
    name = "edittable";
    src = pkgs.fetchzip {
      url = "https://github.com/cosmocode/edittable/archive/master.zip";
      sha256 = "sha256-l+GZdFGp6wyNuCbAZB9IbwpY5c/S4vSW12VP0mJHKXs=";
    };
    sourceRoot = ".";
    installPhase = "mkdir -p $out; cp -R edittable-master/* $out/";
  };

in {
  services.dokuwiki.sites."localhost" = {
    plugins = [ dokuwiki-plugin-edittable ];
  };
};
```

The plugin is enabled automatically. Note that in case of this plugin, we strip the root directory called *edittable-master* and only copy the plugin files to the *out*-folder. Please note that you'll have to manually update the plugin source and checksum in case there's a new version.

### Clean URLs

If supported by the webserver you've choosen (using the `webserver` option), you can enable clean urls or url rewriting by enabling the option [userewrite](https://www.dokuwiki.org/config:userewrite). This means you can access your sites with the simple URL scheme like <http://localhost/my_project> .

`/etc/nixos/configuration.nix`
```nix
services.dokuwiki.sites."localhost".settings = {
  userewrite = true;
};
```

Clean URLs are reported to work with the webserver [Caddy](Caddy.md).

### Anonymous editing

To disable the user authentication completely and make the Wiki editable by anyone (even anonymous users), you can disable the config [useacl](https://www.dokuwiki.org/config:useacl) with the following option

`/etc/nixos/configuration.nix`
```nix
services.dokuwiki.sites."localhost".settings = {
  acluse = false;
};
```

## Tips and tricks

### SSL behind reverse proxy

In case you're running DokuWiki behind a reverse proxy which offers ssl/https to the outside, you might have to enforce https protocol by changing the baseurl

`/etc/nixos/configuration.nix`
```nix
services.dokuwiki.sites."localhost".settings = {
  baseurl = "https://example.org";
};
```

## See also

- [Mediawiki](MediaWiki.md), PHP- and web-based wiki software.
- [Outline](Outline.md), a modern web based wiki and knowledge base for teams.
