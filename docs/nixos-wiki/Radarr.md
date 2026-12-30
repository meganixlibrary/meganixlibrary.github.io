---
title: "Radarr"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Radarr"
license: "MIT"
updated: "2026-12-22"
revision: 36109
categories: ["Applications", "Server"]
---

# Radarr

[Radarr](https://radarr.video/) is a movie collection manager for Usenet and BitTorrent users. It can monitor multiple RSS feeds for new movies and will interface with clients and indexers to grab, sort, and rename them. It can also be configured to automatically upgrade the quality of existing files in the library when a better quality format becomes available. Note that only one type of a given movie is supported. If you want both an 4k version and 1080p version of a given movie you will need multiple instances.

## Setup

Radarr is best installed as a service on NixOS in your configuration.nix.

A basic install can be done using the following options:

```nix
services.radarr = {
  enable = true;
  openFirewall = true;
};
```

The `openFirewall` option is used to open port `7878` on the host firewall.

## Further configuration

Radarr can be further configured using NixOS options.

```nix
services.radarr = {
  #...
  user = "user";
  group = "group";
  dataDir = "path/to/directory";
};
```

Both the `user` and `group` options are used to specify which user and group is used to run Radarr. The `dataDir` option specifies the directory where Radarr stores its data files, and can be set to a custom location. When setting the `dataDir` option, be careful of permissions as a specified user still needs the correct read/write permissions in this directory.

## Postgresql configuration

Radarr uses SQLite by default. It can be configured to use PostgreSQL.

```nix
services.radarr = {
  #...
  settings = {
    postgres.logdbconnectionstring = "Host=/run/postgresql;Database=radarr-logs";
    postgres.maindbconnectionstring = "Host=/run/postgresql;Database=radarr-main";
    server.port = 7878;
  };
};

services.postgresql = {
  enable = true;
  ensureDatabases = [
    "radarr-logs"
    "radarr-main"
  ];
  ensureUsers = [
    {
      name = "radarr";
    }
  ];
};

  systemd.services.radarr-postgres-setup = {
    description = "Grant radarr role ownership to databases";
    after = [
      "postgresql-setup.service"
      "postgresql.service"
    ];
    requires = [ "postgresql.service" ];
    wantedBy = [ "multi-user.target" ];
    serviceConfig = {
      Type = "oneshot";
      User = "postgres";
      RemainAfterExit = true;
    };
    script = ''
      ${pkgs.postgresql}/bin/psql -v ON_ERROR_STOP=1 -d postgres <<'SQL'
      ALTER DATABASE radarr-main OWNER TO radarr;
      ALTER DATABASE radarr-logs OWNER TO radarr;
      SQL

      ${pkgs.postgresql}/bin/psql -v ON_ERROR_STOP=1 -d "radarr-main" <<'SQL'
      GRANT ALL PRIVILEGES ON SCHEMA public TO radarr;
      SQL

      ${pkgs.postgresql}/bin/psql -v ON_ERROR_STOP=1 -d "radarr-logs" <<'SQL'
      GRANT ALL PRIVILEGES ON SCHEMA public TO radarr;
      SQL
    '';
  };
```

This is a minimal configuration to ensure that the necessary databases are created and accessible to Radarr. See the [Radarr Postgres Setup](https://wiki.servarr.com/radarr/postgres-setup) wiki page for information about the databases necessary, supported versions, and migrations. See the [Radarr Environment Variables](https://wiki.servarr.com/radarr/environment-variables) wiki page for information about settings.
