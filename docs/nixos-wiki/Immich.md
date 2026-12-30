---
title: "Immich"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Immich"
license: "MIT"
updated: "2026-10-21"
revision: 35176
categories: ["Server", "Web Applications"]
---

# Immich

[Immich](https://immich.app) is a self-hosted photo and video management solution.

## Installation

To install Immich, add the following to your NixOS configuration:

`/etc/nixos/configuration.nix`
```nix
services.immich.enable = true;
services.immich.port = 2283;
```

To access Immich from other devices via network, add the following as well:

`/etc/nixos/configuration.nix`
```nix
services.immich.host = "0.0.0.0";
services.immich.openFirewall = true;
```

To change Immich’s default log verbosity, you can set the [`IMMICH_LOG_LEVEL`](https://docs.immich.app/install/environment-variables#general) environment variable:

`/etc/nixos/configuration.nix`
```nix
services.immich.environment.IMMICH_LOG_LEVEL = "warn";
```

Or using the settings module like so:

`/etc/nixos/configuration.nix`
```nix
services.immich.settings.logging = {
  enabled = true;
  level = "warn";
};
```

More options are available: [`services.immich.`](https://search.nixos.org/options?show=services.immich.)

## Tips and Tricks

### Reducing Log Verbosity Of Redis

As noted in the [Immich FAQ](https://docs.immich.app/FAQ/#how-can-i-reduce-the-log-verbosity-of-redis), you can reduce Redis log verbosity by setting the log level to warning. In NixOS this is done with the [log Level option](https://search.nixos.org/options?show=services.redis.servers.%3Cname%3E.logLevel) of the Redis server that Immich uses:

`/etc/nixos/configuration.nix`
```nix
services.redis.servers.immich.logLevel = "warning";
```

> **Note:** Valid log levels for Redis are `debug`, `verbose`, `notice`, and `warning`.

### Custom Media Location

While the official Immich documentation recommends modifying `UPLOAD_LOCATION` environmental variable for Docker build, NixOS does not support modifying it. Instead, [`services.immich.mediaLocation`](https://search.nixos.org/options?show=services.immich.mediaLocation) may be used, which simply sets [`IMMICH_MEDIA_LOCATION`](https://docs.immich.app/install/environment-variables/) variable, while this is not recommended in the official documentation:

`/etc/nixos/configuration.nix`
```nix
services.immich.mediaLocation = "/var/lib/immich";
```

> **Warning:** If you have used Immich before, changing this option will completely stop Immich service, disabling access from browser. You may need to reset / remove Postgresql database.

> **Note:** If you only need to change the location where raw data is stored, [External Libraries](https://docs.immich.app/guides/external-library/) may be used.

### Enabling Hardware Accelerated Video Transcoding

Add the Immich user to the `render` and `video` groups, override the `PrivateDevices` service config setting to allow the service to access `/dev/dri/` and enable [Accelerated Video Playback](Accelerated_Video_Playback.md) on your system:

`/etc/nixos/configuration.nix`
```nix
# `null` will give access to all devices.
# You may want to restrict this by using something like `[ "/dev/dri/renderD128" ]`
services.immich.accelerationDevices = null;

hardware.graphics = {
 # ...
 # See: https://wiki.nixos.org/wiki/Accelerated_Video_Playback
};

users.users.immich.extraGroups = [ "video" "render" ];
```

### Using Immich behind Nginx

This is a typical [Nginx](Nginx.md) configuration for Immich:

`/etc/nixos/configuration.nix`
```nix
services.nginx.virtualHosts."immich.example.com" = {
  enableACME = true;
  forceSSL = true;
  locations."/" = {
    proxyPass = "http://[::1]:${toString config.services.immich.port}";
    proxyWebsockets = true;
    recommendedProxySettings = true;
    extraConfig = ''
      client_max_body_size 50000M;
      proxy_read_timeout   600s;
      proxy_send_timeout   600s;
      send_timeout         600s;
    '';
  };
};
```

### Using borg for backups

Following Immichs [backup docs](https://immich.app/docs/administration/backup-and-restore/) and [backup script](https://immich.app/docs/guides/template-backup-script) an automated backup using [Borg backup](Borg_backup.md) could look something like this:

`/etc/nixos/configuration.nix`
```nix
services.borgbackup.jobs."Immich" = {
  paths = config.services.immich.mediaLocation;
  repo = "<path-to-borg-repo>";
  startAt = "Sat 04:00";
  compression = "zstd";
  encryption.mode = "none";
  prune.keep = {
    last = 2;
  };
};
```

Make sure to manually create a borg repo at the desired location beforehand with `sudo borg init --encryption=none <path-to-borg-repo>`

## Troubleshooting

### Fixing PostgreSQL database issue after 25.05 upgrade

#### PostgreSQL collation version mismatch

After upgrading you might run into an issue like this, leading to immich-server continuously failing and restarting:

```
Jul 01 14:23:12 server2 immich[178592]: Postgres notice: {
Jul 01 14:23:12 server2 immich[178592]:   severity_local: 'WARNING',
Jul 01 14:23:12 server2 immich[178592]:   severity: 'WARNING',
Jul 01 14:23:12 server2 immich[178592]:   code: '01000',
Jul 01 14:23:12 server2 immich[178592]:   message: 'database "immich" has a collation version mismatch',
Jul 01 14:23:12 server2 immich[178592]:   detail: 'The database was created using collation version 2.39, but the operating system provides version 2.40.',
Jul 01 14:23:12 server2 immich[178592]:   hint: 'Rebuild all objects in this database that use the default collation and run ALTER DATABASE immich REFRESH COLLATION VERSION,>
Jul 01 14:23:12 server2 immich[178592]:   file: 'postinit.c',
Jul 01 14:23:12 server2 immich[178592]:   line: '477',
Jul 01 14:23:12 server2 immich[178592]:   routine: 'CheckMyDatabase'
Jul 01 14:23:12 server2 immich[178592]: }
```

To fix this, run `sudo -u immich psql -d immich` and execute these two commands:

```sql
ALTER DATABASE immich REFRESH COLLATION VERSION;
REINDEX DATABASE immich;
```

### Immich server too old on NixOS stable

If you encounter errors like `Error processing stream` or `Error in runInIsolateGentle for remote-sync` on Android/iOS clients, the cause may be that the Immich server version packaged in `nixos-stable` is behind the mobile apps.

You can use the Immich package from `nixos-unstable` while keeping the rest of your system on stable. Add the following to the top of your `/etc/nixos/configuration.nix`:

```nix
let
  unstableTarball = fetchTarball "https://github.com/NixOS/nixpkgs/archive/nixos-unstable.tar.gz";
in {
  nixpkgs.config = {
    packageOverrides = pkgs: {
      unstable = import unstableTarball {
        config = config.nixpkgs.config;
      };
    };
  };
}
```

Then override the Immich package in your service config:

```nix
services.immich.package = pkgs.unstable.immich;
```
