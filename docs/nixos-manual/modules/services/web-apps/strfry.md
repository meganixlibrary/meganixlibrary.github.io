---
title: "strfry"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#module-services-strfry"
license: "MIT"
---

# strfry

strfry is a relay for the [nostr protocol](https://github.com/nostr-protocol/nostr).

## Basic usage

By default, the module will execute strfry:

```nix
{ ... }:

{
  services.strfry.enable = true;
}
```

It runs in the systemd service named `strfry`.

## Reverse Proxy

You can configure nginx as a reverse proxy with:

```nix
{ ... }:

{
  security.acme = {
    acceptTerms = true;
    defaults.email = "foo@bar.com";
  };

  services.nginx.enable = true;
  services.nginx.virtualHosts."strfry.example.com" = {
    addSSL = true;
    enableACME = true;
    locations."/" = {
      proxyPass = "http://127.0.0.1:${toString config.services.strfry.settings.relay.port}";
      proxyWebsockets = true; # nostr uses websockets
    };
  };

  services.strfry.enable = true;
}
```
