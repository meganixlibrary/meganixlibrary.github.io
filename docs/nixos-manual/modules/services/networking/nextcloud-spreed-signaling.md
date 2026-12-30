---
title: "Spreed standalone signaling server"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#module-services-nextcloud-spreed-signaling"
license: "MIT"
---

# Spreed standalone signaling server

`pkgs.nextcloud-spreed-signaling` is a standalone signaling server for use with [Nextcloud Talk](https://apps.nextcloud.com/apps/spreed), as a "High Performance Backend". The project is situated at <https://github.com/strukturag/nextcloud-spreed-signaling>.

Upstream's documentation for setting up a signaling server can be found at <https://github.com/strukturag/nextcloud-spreed-signaling#setup-of-nextcloud-talk>.

The method of choice for running the signaling server is [`services.nextcloud-spreed-signaling`](../../../../nixos-options/services/nextcloud-spreed-signaling.md#servicesnextcloud-spreed-signalingenable).

To set up `nextcloud-spreed-signaling` as a high performance backend, the following minimal configuration can provide a good starting point:

```nix
{
  services.nextcloud-spreed-signaling = {
    enable = true;

    # optional, recommended by upstream instead of connecting to the signaling server directly
    # see https://github.com/strukturag/nextcloud-spreed-signaling?tab=readme-ov-file#setup-of-frontend-webserver
    configureNginx = true;
    hostName = "talk.mydomain.org";

    backends.nextcloud = {
      urls = [ "https://cloud.example.com" ];
      secretFile = "/run/secrets/nextcloud";
    };
    settings = {
      clients = {
        internalsecretFile = "/run/secrets/internalsecret";
      };
      sessions = {
        hashkeyFile = "/run/secrets/hashkey";
        blockkeyFile = "/run/secrets/blockkey";
      };
      http = {
        listen = "127.0.0.1:8080";
      };
    };
  };

  # optional, for SSL support
  services.nginx.virtualHosts."${config.services.nextcloud-spreed-signaling.hostName}" = {
    enableACME = true;
    forceSSL = true;
  };
}
```

## NATS

By default, `services.nextcloud-spreed-signaling` uses an internal / loopback NATS implementation. To connect to an actual NATS backend (e.g. one enabled via `services.nats`), set [`services.nextcloud-spreed-signaling.settings.nats.url`](../../../../nixos-options/services/nextcloud-spreed-signaling.md#servicesnextcloud-spreed-signalingsettingsnatsurl) to the URL of your NATS backend.

## Configuration & Secrets Management

Configuration is done declaratively via [`services.nextcloud-spreed-signaling.settings`](../../../../nixos-options/services/nextcloud-spreed-signaling.md#servicesnextcloud-spreed-signalingsettings). Secrets that are normally embedded into the server config file (e.g. `clients.internalsecret`) can be declared using auxiliary options that take in a file path instead, e.g. [`services.nextcloud-spreed-signaling.settings.clients.internalsecretFile`](../../../../nixos-options/services/nextcloud-spreed-signaling.md#servicesnextcloud-spreed-signalingsettingsclientsinternalsecretfile). On startup, the secrets contained within the files will be substituted in the server's config file.

Backends (Nextcloud installations to be given access permissions) are configured via [`services.nextcloud-spreed-signaling.backends`](../../../../nixos-options/services/nextcloud-spreed-signaling.md#servicesnextcloud-spreed-signalingbackends) and will automatically populate the `backend.backends` config entry with the correct values.

Many config options have been adapted to better suit Nix' declarative style, e.g. "comma-separated lists" can be declared using proper Nix lists instead.

Any other attributes that are not explicitly listed as Nix options will be copied into the config verbatim. See <https://github.com/strukturag/nextcloud-spreed-signaling/blob/master/server.conf.in> for a comprehensive overview of possible configuration options.
