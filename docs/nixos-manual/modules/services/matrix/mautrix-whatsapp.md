---
title: "Mautrix-Whatsapp"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#module-services-mautrix-whatsapp"
license: "MIT"
---

# Mautrix-Whatsapp

[Mautrix-Whatsapp](https://github.com/mautrix/whatsapp) is a Matrix-Whatsapp puppeting bridge.

## Configuration

1.  Set [`services.mautrix-whatsapp.enable`](../../../../nixos-options/services/mautrix-whatsapp.md#servicesmautrix-whatsappenable) to `true`. The service will use SQLite by default.
2.  To create your configuration check the default configuration for [`services.mautrix-whatsapp.settings`](../../../../nixos-options/services/mautrix-whatsapp.md#servicesmautrix-whatsappsettings). To obtain the complete default configuration, run `nix-shell -p mautrix-whatsapp --run "mautrix-whatsapp -c default.yaml -e"`.

> **Warning:** Mautrix-Whatsapp allows for some options like `encryption.pickle_key`, `provisioning.shared_secret`, to allow the value `generate` to be set. Since the configuration file is regenerated on every start of the service, the generated values would be discarded and might break your installation. Instead, set those values via [`services.mautrix-whatsapp.environmentFile`](../../../../nixos-options/services/mautrix-whatsapp.md#servicesmautrix-whatsappenvironmentfile).

## Migrating from an older configuration

With Mautrix-Whatsapp v0.11.0 the configuration has been rearranged. Mautrix-Whatsapp performs an automatic configuration migration so your pre-0.7.0 configuration should just continue to work.

In case you want to update your NixOS configuration, compare the migrated configuration at `/var/lib/mautrix-whatsapp/config.yaml` with the default configuration (`nix-shell -p mautrix-whatsapp --run "mautrix-whatsapp -c example.yaml -e"`) and update your module configuration accordingly.
