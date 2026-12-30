---
title: "MediaWiki"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/MediaWiki"
license: "MIT"
updated: "2026-10-23"
revision: 35182
categories: ["PHP", "Guide", "Server", "Web Applications"]
aliases: ["Mediawiki"]
---

# MediaWiki

[MediaWiki](https://mediawiki.org/) ([wikipedia:en:MediaWiki](https://en.wikipedia.org/wiki/en:MediaWiki)) is available as a [module](NixOS_modules.md).

## Configuration Examples

### Small Configuration

```nix
services.mediawiki = {
  enable = true;
  name = "Sample MediaWiki";
  httpd.virtualHost = {
    hostName = "example.com";
    adminAddr = "admin@example.com";
  };
  # Administrator account username is admin.
  # Set initial password to "cardbotnine" for the account admin.
  passwordFile = pkgs.writeText "password" "cardbotnine";
  extraConfig = ''
    # Disable anonymous editing
    $wgGroupPermissions['*']['edit'] = false;
  '';

  extensions = {
    # some extensions are included and can enabled by passing null
    VisualEditor = null;

    # https://www.mediawiki.org/wiki/Extension:TemplateStyles
    TemplateStyles = pkgs.fetchzip {
      url = "https://extdist.wmflabs.org/dist/extensions/TemplateStyles-REL1_40-5c3234a.tar.gz";
      hash = "sha256-IygCDgwJ+hZ1d39OXuJMrkaxPhVuxSkHy9bWU5NeM/E=";
    };
  };
};
```

## Web Server

By default, the `services.mediawiki` module creates a `services.httpd.virtualHost` which can be configured via the `services.mediawiki.httpd.virtualHost` submodule.

If you are using another web server (like [Nginx](Nginx.md)), you can configure MediaWiki for a reverse proxy with the `services.mediawiki.virtualHost.listen` option:

```nix
services.mediawiki.httpd.virtualHost.listen = [
  {
    ip = "127.0.0.1";
    port = 8080;
    ssl = false;
  }
];
```

Alternatively, `services.mediawiki.webserver` can be set to `"nginx"` to use nginx instead of apache.

## Troubleshooting

### Edit php.ini

A [php-fpm](Phpfpm.md) pool is automatically created when Mediawiki is enabled. The `php.ini` file can be modified by using `phpOptions`. The following example shows how to increase the allowed file upload size.

```nix
services.phpfpm.pools.mediawiki.phpOptions = ''
    upload_max_filesize = 10M
    post_max_size = 15M
'';
```

## See Also

- [Configuration of the NixOS wiki](https://github.com/NixOS/nixos-wiki-infra)
- [nixos/tests/mediawiki.nix](https://github.com/NixOS/nixpkgs/blob/master/nixos/tests/mediawiki.nix)
- [Dokuwiki](Dokuwiki.md), simple PHP- and web-based wiki software which uses file based storage for its content.
- [Outline](Outline.md), a modern web based wiki and knowledge base for teams.
