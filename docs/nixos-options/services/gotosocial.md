---
title: "services.gotosocial"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gotosocial"
license: "MIT"
options: 6
---

# services.gotosocial

## `services.gotosocial.enable`

Whether to enable ActivityPub social network server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/gotosocial.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotosocial.nix)

## `services.gotosocial.package`

The gotosocial package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gotosocial
```

**Declared in:** [nixos/modules/services/web-apps/gotosocial.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotosocial.nix)

## `services.gotosocial.environmentFile`

File path containing environment variables for configuring the GoToSocial service in the format of an EnvironmentFile as described by [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

This option could be used to pass sensitive configuration to the GoToSocial daemon.

Please refer to the Environment Variables section in the [documentation](https://docs.gotosocial.org/en/latest/configuration/).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/root/nixos/secrets/gotosocial.env"
```

**Declared in:** [nixos/modules/services/web-apps/gotosocial.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotosocial.nix)

## `services.gotosocial.openFirewall`

Open the configured port in the firewall. Using a reverse proxy instead is highly recommended.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/gotosocial.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotosocial.nix)

## `services.gotosocial.settings`

Contents of the GoToSocial YAML config.

Please refer to the [documentation](https://docs.gotosocial.org/en/latest/configuration/) and [example config](https://github.com/superseriousbusiness/gotosocial/blob/main/example/config.yaml).

Please note that the `host` option cannot be changed later so it is important to configure this correctly before you start GoToSocial.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  application-name = "gotosocial";
  bind-address = "127.0.0.1";
  db-address = "/var/lib/gotosocial/database.sqlite";
  db-type = "sqlite";
  port = 8080;
  protocol = "https";
  storage-local-base-path = "/var/lib/gotosocial/storage";
}
```

**Example:**

```nix
{
  application-name = "My GoToSocial";
  host = "gotosocial.example.com";
}
```

**Declared in:** [nixos/modules/services/web-apps/gotosocial.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotosocial.nix)

## `services.gotosocial.setupPostgresqlDB`

Whether to setup a local postgres database and populate the `db-type` fields in `services.gotosocial.settings`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/gotosocial.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/gotosocial.nix)
