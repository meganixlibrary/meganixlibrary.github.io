---
title: "Pocket ID"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Pocket_ID"
license: "MIT"
updated: "2026-05-28"
revision: 32082
---

# Pocket ID

**Pocket ID** ([website](https://pocket-id.org/)) provides a simple Open ID Connector based on *passkeys*.

## Sample config

This a basic config using sops-nix ([repo](https://github.com/mic92/sops-nix)) to store the encryption key.

`/etc/nixos/configuration.nix`
```nix
{config, ...}: {
  sops.secrets."pocket_id".owner = config.services.pocket-id.user;

  services.pocket-id = {
    enable = true;
    credentials = {
      ENCRYPTION_KEY = config.sops.secrets."pocket_id".path;
    };
    settings = {
      # <https://pocket-id.org/docs/configuration/environment-variables>
      APP_URL = "https://id.yourwebsite.com";
      TRUST_PROXY = true;
      HOST = "127.0.0.1";
      PORT = 1411;
    };
  };
}
```
