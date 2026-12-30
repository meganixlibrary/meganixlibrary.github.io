---
title: "services.akkoma"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.akkoma"
license: "MIT"
options: 97
---

# services.akkoma

## `services.akkoma.enable`

Whether to enable Akkoma.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.package`

The akkoma package to use.

**Type:** `package`

**Default:**

```nix
pkgs.akkoma
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config`

Configuration for Akkoma. The attributes are serialised to Elixir DSL.

Refer to <https://docs.akkoma.dev/stable/configuration/cheatsheet/> for configuration options.

Settings containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to.

**Type:** `open submodule of attribute set of attribute set of (Elixir value)`

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":joken".":default_signer"`

JWT signing secret.

The attribute `_secret` should point to a file containing the secret.

This secret can be generated as follows:

```ShellSession
$ tr -dc 'A-Za-z0-9-._~' </dev/urandom | head -c 64
```

**Type:** `secret value`

**Default:**

```nix
{
  _secret = "/var/lib/secrets/akkoma/jwt-signer";
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":logger".":ex_syslogger".level`

Log level.

Refer to <https://hexdocs.pm/logger/Logger.html#module-levels> for options.

**Type:** `non-empty string`

**Default:**

```nix
":info"
```

**Example:**

```nix
":warning"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma".":frontends"`

Frontend configuration.

Users should rely on the default value and prefer to configure frontends through [`config.services.akkoma.frontends`](#servicesakkomafrontends).

**Type:** `Elixir value`

**Default:**

```nix
lib.mapAttrs (key: val:
  (pkgs.formats.elixirConf { }).lib.mkMap { name = val.name; ref = val.ref; })
  config.services.akkoma.frontends;
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma".":instance".description`

Instance description.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma".":instance".email`

Instance administrator email.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma".":instance".name`

Instance name.

**Type:** `non-empty string`

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma".":instance".static_dir`

Directory of static files.

This directory can be built using a derivation, or it can be managed as mutable state by setting the option to an absolute path.

**Type:** `absolute path`

**Default:**

Derivation gathering the following paths into a directory:

- [`services.akkoma.frontends`](#servicesakkomafrontends)
- [`services.akkoma.extraStatic`](#servicesakkomaextrastatic)

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma".":instance".upload_dir`

Directory where Akkoma will put uploaded files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/akkoma/uploads"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma".":media_proxy".enabled`

Whether to enable proxying of remote media through the instance's proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma".":media_proxy".base_url`

Base path for the media proxy. Whilst this can just be set to a subdirectory of the main domain, it is now recommended to use a different subdomain.

**Type:** `null or non-empty string`

**Default:**

```nix
if lib.versionOlder config.system.stateVersion "24.05"
then "$\{httpConf.scheme}://$\{httpConf.host}:$\{toString httpConf.port}"
else null;
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Repo"`

Database configuration.

Refer to <https://hexdocs.pm/ecto_sql/Ecto.Adapters.Postgres.html#module-connection-options> for options.

**Type:** `Elixir value`

**Default:**

```nix
{
  adapter = (pkgs.formats.elixirConf { }).lib.mkRaw "Ecto.Adapters.Postgres";
  socket_dir = "/run/postgresql";
  username = config.services.akkoma.user;
  database = "akkoma";
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Upload".base_url`

Base path which uploads will be stored at. Whilst this can just be set to a subdirectory of the main domain, it is now recommended to use a different subdomain.

**Type:** `non-empty string`

**Default:**

```nix
if lib.versionOlder config.system.stateVersion "24.05"
then "$\{httpConf.scheme}://$\{httpConf.host}:$\{toString httpConf.port}/media/"
else null;
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Web.Endpoint".http.ip`

Listener IP address or Unix socket path.

The value is automatically converted to Elixir’s internal address representation during serialisation.

**Type:** `absolute path or IPv4 or IPv6 address`

**Default:**

```nix
"/run/akkoma/socket"
```

**Example:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Web.Endpoint".http.port`

Listener port number.

Must be 0 if using a Unix socket.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if isAbsolutePath config.services.akkoma.config.:pleroma"."Pleroma.Web.Endpoint".http.ip
  then 0
  else 4000;
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Web.Endpoint".live_view.signing_salt`

LiveView signing salt.

The attribute `_secret` should point to a file containing the secret.

This salt can be generated as follows:

```ShellSession
$ tr -dc 'A-Za-z0-9-._~' </dev/urandom | head -c 8
```

**Type:** `secret value`

**Default:**

```nix
{
  _secret = "/var/lib/secrets/akkoma/liveview-salt";
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Web.Endpoint".secret_key_base`

Secret key used as a base to generate further secrets for encrypting and signing data.

The attribute `_secret` should point to a file containing the secret.

This key can generated can be generated as follows:

```ShellSession
$ tr -dc 'A-Za-z-._~' </dev/urandom | head -c 64
```

**Type:** `secret value`

**Default:**

```nix
{
  _secret = "/var/lib/secrets/akkoma/key-base";
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Web.Endpoint".signing_salt`

Signing salt.

The attribute `_secret` should point to a file containing the secret.

This salt can be generated as follows:

```ShellSession
$ tr -dc 'A-Za-z0-9-._~' </dev/urandom | head -c 8
```

**Type:** `secret value`

**Default:**

```nix
{
  _secret = "/var/lib/secrets/akkoma/signing-salt";
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Web.Endpoint".url.host`

Domain name of the instance.

**Type:** `non-empty string`

**Default:**

```nix
config.networking.fqdn
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Web.Endpoint".url.port`

External port number.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":pleroma"."Pleroma.Web.Endpoint".url.scheme`

URL scheme.

**Type:** `non-empty string`

**Default:**

```nix
"https"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":web_push_encryption"`

Web Push Notifications configuration.

The necessary key pair can be generated as follows:

```ShellSession
$ nix-shell -p nodejs --run 'npx web-push generate-vapid-keys'
```

**Type:** `open submodule of (Elixir value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":web_push_encryption".":vapid_details".private_key`

base64-encoded private ECDH key.

The attribute `_secret` should point to a file containing the secret.

**Type:** `secret value`

**Default:**

```nix
{
  _secret = "/var/lib/secrets/akkoma/vapid-private";
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":web_push_encryption".":vapid_details".public_key`

base64-encoded public ECDH key.

**Type:** `non-empty string or secret value`

**Default:**

```nix
{
  _secret = "/var/lib/secrets/akkoma/vapid-public";
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.config.":web_push_encryption".":vapid_details".subject`

mailto URI for administrative contact.

**Type:** `non-empty string`

**Default:**

```nix
"mailto:${config.services.akkoma.config.":pleroma".":instance".email}"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.dist.address`

Listen address for Erlang distribution protocol and Port Mapper Daemon (epmd).

**Type:** `IPv4 or IPv6 address`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.dist.cookie`

Erlang release cookie.

If set to `null`, a temporary random cookie will be generated.

**Type:** `null or secret value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  _secret = "/var/lib/secrets/akkoma/releaseCookie";
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.dist.epmdPort`

TCP port to bind Erlang Port Mapper Daemon to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4369
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.dist.extraFlags`

Extra flags to pass to Erlang

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "+sbwt"
  "none"
  "+sbwtdcpu"
  "none"
  "+sbwtdio"
  "none"
]
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.dist.portMax`

Upper bound for Erlang distribution protocol TCP port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
65535
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.dist.portMin`

Lower bound for Erlang distribution protocol TCP port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
49152
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.extraPackages`

List of extra packages to include in the executable search path of the service unit. These are needed by various configurable components such as:

- ExifTool for the `Pleroma.Upload.Filter.Exiftool` upload filter,
- ImageMagick for still image previews in the media proxy as well as for the `Pleroma.Upload.Filters.Mogrify` upload filter, and
- ffmpeg for video previews in the media proxy.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [ exiftool ffmpeg-headless imagemagick ]
```

**Example:**

```nix
with pkgs; [ exiftool ffmpeg-full imagemagick ]
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.extraStatic`

Attribute set of extra paths to add to the static files directory.

Do not add frontends here. These should be configured through [`services.akkoma.frontends`](#servicesakkomafrontends).

**Type:** `null or (attribute set of path in the Nix store)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  "emoji/blobs.gg" = pkgs.blobs_gg;
  "static/terms-of-service.html" = pkgs.writeText "terms-of-service.html" ''
    …
  '';
  "favicon.png" = let
    rev = "697a8211b0f427a921e7935a35d14bb3e32d0a2c";
  in pkgs.stdenvNoCC.mkDerivation {
    name = "favicon.png";

    src = pkgs.fetchurl {
      url = "https://raw.githubusercontent.com/TilCreator/NixOwO/${rev}/NixOwO_plain.svg";
      hash = "sha256-tWhHMfJ3Od58N9H5yOKPMfM56hYWSOnr/TGCBi8bo9E=";
    };

    nativeBuildInputs = with pkgs; [ librsvg ];

    dontUnpack = true;
    installPhase = ''
      rsvg-convert -o $out -w 96 -h 96 $src
    '';
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.frontends`

Akkoma frontends.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  primary = {
    package = pkgs.akkoma-fe;
    name = "akkoma-fe";
    ref = "stable";
  };
  admin = {
    package = pkgs.akkoma-admin-fe;
    name = "admin-fe";
    ref = "stable";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.frontends.<name>.package`

Akkoma frontend package.

**Type:** `package`

**Example:**

```nix
pkgs.akkoma-fe
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.frontends.<name>.name`

Akkoma frontend name.

**Type:** `non-empty string`

**Example:**

```nix
"akkoma-fe"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.frontends.<name>.ref`

Akkoma frontend reference.

**Type:** `non-empty string`

**Example:**

```nix
"stable"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.group`

Group account under which Akkoma runs.

**Type:** `non-empty string`

**Default:**

```nix
"akkoma"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.initDb.enable`

Whether to automatically initialise the database on startup. This will create a database role and database if they do not already exist, and (re)set the role password and the ownership of the database.

This setting can be used safely even if the database already exists and contains data.

The database settings are configured through [`config.services.akkoma.config.":pleroma"."Pleroma.Repo"`](#servicesakkomaconfigpleromapleromarepo).

If disabled, the database has to be set up manually:

```SQL
CREATE ROLE akkoma LOGIN;

CREATE DATABASE akkoma
  OWNER akkoma
  TEMPLATE template0
  ENCODING 'utf8'
  LOCALE 'C';

\connect akkoma
CREATE EXTENSION IF NOT EXISTS citext;
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
```

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.initDb.password`

Password of the database user to initialise the database with.

If set to `null`, no password will be used.

The attribute `_secret` should point to a file containing the secret.

**Type:** `null or secret value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.initDb.username`

Name of the database user to initialise the database with.

This user is required to have the `CREATEROLE` and `CREATEDB` capabilities.

**Type:** `non-empty string`

**Default:**

```nix
config.services.postgresql.superUser
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.initSecrets`

Whether to initialise non‐existent secrets with random values.

If enabled, appropriate secrets for the following options will be created automatically if the files referenced in the `_secrets` attribute do not exist during startup.

- `config.":pleroma"."Pleroma.Web.Endpoint".secret_key_base`
- `config.":pleroma"."Pleroma.Web.Endpoint".signing_salt`
- `config.":pleroma"."Pleroma.Web.Endpoint".live_view.signing_salt`
- `config.":web_push_encryption".":vapid_details".private_key`
- `config.":web_push_encryption".":vapid_details".public_key`
- `config.":joken".":default_signer"`

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.installWrapper`

Whether to install a wrapper around `pleroma_ctl` to simplify administration of the Akkoma instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx`

Extra configuration for the nginx virtual host of Akkoma.

If set to `null`, no virtual host will be added to the nginx configuration.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.enableACME`

Whether to ask Let's Encrypt to sign a certificate for this vhost. Alternately, you can use an existing certificate through `useACMEHost`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.acmeFallbackHost`

Host which to proxy requests to if ACME challenge is not found. Useful if you want multiple hosts to be able to verify the same domain name.

With this option, you could request certificates for the present domain with an ACME client that is running on another host, which you would specify here.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.acmeRoot`

Directory for the ACME challenge, which is **public**. Don't put certs or keys in here. Set to null to inherit from config.security.acme.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/acme/acme-challenge"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.addSSL`

Whether to enable HTTPS in addition to plain HTTP. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.basicAuth`

Basic Auth protection for a vhost.

WARNING: This is implemented to store the password in plain text in the Nix store.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user = "password";
};
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.default`

Makes this vhost the default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.extraConfig`

These lines go to the end of the vhost verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.forceSSL`

Whether to add a separate nginx server block that redirects (defaults to 301, configurable with `redirectCode`) all plain HTTP traffic to HTTPS. This will set defaults for `listen` to listen on all interfaces on the respective default ports (80, 443), where the non-SSL listens are used for the redirect vhosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.globalRedirect`

If set, all requests for this host are redirected (defaults to 301, configurable with `redirectCode`) to the given hostname.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"newserver.example.org"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.http2`

Whether to enable the HTTP/2 protocol. Note that (as of writing) due to nginx's implementation, to disable HTTP/2 you have to disable it on all vhosts that use a given IP address / port. If there is one server block configured to enable http2, then it is enabled for all server blocks on this IP. See <https://stackoverflow.com/a/39466948/263061>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.http3`

Whether to enable the HTTP/3 protocol. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that HTTP/3 support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/> HTTP/3 availability must be manually advertised, preferably in each location block.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.http3_hq`

Whether to enable the HTTP/0.9 protocol negotiation used in QUIC interoperability tests. This requires activating the QUIC transport protocol `services.nginx.virtualHosts.<name>.quic = true;`. Note that special application protocol support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.kTLS`

Whether to enable kTLS support. Implementing TLS in the kernel (kTLS) improves performance by significantly reducing the need for copying operations between user space and the kernel. Required Nginx version 1.21.4 or later.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.listen`

Listen addresses and ports for this virtual host. IPv6 addresses must be enclosed in square brackets. Note: this option overrides `addSSL` and `onlySSL`.

If you only want to set the addresses manually and not the ports, take a look at `listenAddresses`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    addr = "195.154.1.1";
    port = 443;
    ssl = true;
  }
  {
    addr = "192.154.1.1";
    port = 80;
  }
  {
    addr = "unix:/var/run/nginx.sock";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.listen.*.addr`

Listen address.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.listen.*.extraParameters`

Extra parameters of this listen directive.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "backlog=1024"
  "deferred"
]
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.listen.*.port`

Port number to listen on. If unset and the listen address is not a socket then nginx defaults to 80.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.listen.*.proxyProtocol`

Enable PROXY protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.listen.*.ssl`

Enable SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.listenAddresses`

Listen addresses for this virtual host. Compared to `listen` this only sets the addresses and the ports are chosen automatically.

Note: This option overrides `networking.enableIPv6`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "127.0.0.1"
  "[::1]"
]
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations`

Declarative location config

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/" = {
    proxyPass = "http://localhost:3000";
  };
};
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.alias`

Alias directory for requests.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/your/alias/directory"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.basicAuth`

Basic Auth protection for a vhost.

WARNING: This is implemented to store the password in plain text in the Nix store.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user = "password";
};
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.basicAuthFile`

Basic Auth password file for a vhost. Can be created by running `nix-shell --packages apacheHttpd --run 'htpasswd -B -c FILENAME USERNAME'`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.extraConfig`

These lines go to the end of the location verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.fastcgiParams`

FastCGI parameters to override. Unlike in the Nginx configuration file, overriding only some default parameters won't unset the default values for other parameters.

**Type:** `attribute set of (string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.index`

Adds index directive.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"index.php index.html"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.priority`

Order of this location block in relation to the others in the vhost. The semantics are the same as with `lib.mkOrder`. Smaller values have a greater priority.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.proxyPass`

Adds proxy_pass directive and sets recommended proxy headers if recommendedProxySettings is enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://www.example.org/"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.proxyWebsockets`

Whether to support proxying websocket connections with HTTP/1.1.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.recommendedProxySettings`

Enable recommended proxy settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedProxySettings
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.recommendedUwsgiSettings`

Enable recommended uwsgi settings.

**Type:** `boolean`

**Default:**

```nix
config.services.nginx.recommendedUwsgiSettings
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.return`

Adds a return directive, for e.g. redirections.

**Type:** `null or string or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
"301 http://example.com$request_uri"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.root`

Root directory for requests.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/your/root/directory"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.tryFiles`

Adds try_files directive.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"$uri =404"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.useGrpcErrorPages`

Whether to configure error codes to be emitted as gRPC-compatible errors.

Should be set when proxying gRPC, and returning responses from nginx (like when adding authentication).

This defines a few `@grpc-*` locations inside the containing vhost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.locations.<name>.uwsgiPass`

Adds uwsgi_pass directive and sets recommended proxy headers if recommendedUwsgiSettings is enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"unix:/run/example/example.sock"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.onlySSL`

Whether to enable HTTPS and reject plain HTTP connections. This will set defaults for `listen` to listen on all interfaces on port 443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.quic`

Whether to enable the QUIC transport protocol. Note that QUIC support is experimental and *not* yet recommended for production. Read more at <https://quic.nginx.org/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.redirectCode`

HTTP status used by `globalRedirect` and `forceSSL`. Possible usecases include temporary (302, 307) redirects, keeping the request method and body (307, 308), or explicitly resetting the method to GET (303). See <https://developer.mozilla.org/en-US/docs/Web/HTTP/Redirections>.

**Type:** `integer between 300 and 399 (both inclusive)`

**Default:**

```nix
301
```

**Example:**

```nix
308
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.rejectSSL`

Whether to listen for and reject all HTTPS connections to this vhost. Useful in [default](nginx/virtualHosts.md#servicesnginxvirtualhostsnamedefault) server blocks to avoid serving the certificate for another vhost. Uses the `ssl_reject_handshake` directive available in nginx versions 1.19.4 and above.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.reuseport`

Create an individual listening socket . It is required to specify only once on one of the hosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.root`

The path of the web root directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/data/webserver/docs"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.serverAliases`

Additional names of virtual hosts served by this virtual host configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "www.example.org"
  "example.org"
]
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.serverName`

Name of this virtual host. Defaults to attribute name in virtualHosts.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.org"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.sslCertificate`

Path to server SSL certificate.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.sslCertificateKey`

Path to server SSL certificate key.

**Type:** `absolute path`

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.sslTrustedCertificate`

Path to root SSL certificate for stapling and client certificates.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.cacert}/etc/ssl/certs/ca-bundle.crt"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.nginx.useACMEHost`

A host of an existing Let's Encrypt certificate to use. This is useful if you have many subdomains and want to avoid hitting the [rate limit](https://letsencrypt.org/docs/rate-limits). Alternately, you can generate a certificate through `enableACME`. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)

## `services.akkoma.user`

User account under which Akkoma runs.

**Type:** `non-empty string`

**Default:**

```nix
"akkoma"
```

**Declared in:** [nixos/modules/services/web-apps/akkoma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/akkoma.nix)
