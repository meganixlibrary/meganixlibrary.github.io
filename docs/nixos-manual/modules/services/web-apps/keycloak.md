---
title: "Keycloak"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#module-services-keycloak"
license: "MIT"
---

# Keycloak

[Keycloak](https://www.keycloak.org/) is an open source identity and access management server with support for [OpenID Connect](https://openid.net/connect/), [OAUTH 2.0](https://oauth.net/2/) and [SAML 2.0](https://en.wikipedia.org/wiki/SAML_2.0).

## Administration

An administrative user with the username `admin` is automatically created in the `master` realm. Its initial password can be configured by setting [`services.keycloak.initialAdminPassword`](../../../../nixos-options/services/keycloak.md#serviceskeycloakinitialadminpassword) and defaults to `changeme`. The password is not stored safely and should be changed immediately in the admin panel.

Refer to the [Keycloak Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/index.html) for information on how to administer your Keycloak instance.

## Database access

Keycloak can use PostgreSQL, MariaDB or MySQL, as set by [`services.keycloak.database.type`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabasetype).

If [`services.keycloak.database.createLocally`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabasecreatelocally) is enabled (the default), the selected database is enabled and a `keycloak` database and user are created. Keycloak connects to it over its Unix socket without a password.

External database access can be configured by setting [`services.keycloak.database.createLocally`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabasecreatelocally) to `false` and setting [`services.keycloak.database.host`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabasehost), [`services.keycloak.database.name`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabasename), [`services.keycloak.database.username`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabaseusername), [`services.keycloak.database.useSSL`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabaseusessl) and [`services.keycloak.database.caCert`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabasecacert) as appropriate. Note that you need to manually create the database and allow the configured database user full access to it.

When connecting over TCP, [`services.keycloak.database.passwordFile`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabasepasswordfile) must be set to the path to a file containing the password used to log in to the database.

> **Warning:** The path should be provided as a string, not a Nix path, since Nix paths are copied into the world readable Nix store.

## Unix socket authentication

Keycloak can connect via Unix socket, avoiding the need for a database password.

To use Unix sockets with an external database, set [`services.keycloak.database.host`](../../../../nixos-options/services/keycloak.md#serviceskeycloakdatabasehost) to the socket directory for PostgreSQL (e.g., `/run/postgresql`) or the socket file for MySQL and MariaDB (e.g., `/run/mysqld/mysqld.sock`). The required junixsocket plugins are added automatically.

## Hostname

The hostname is used to build the public URL used as base for all frontend requests and must be configured through [`services.keycloak.settings.hostname`](../../../../nixos-options/services/keycloak.md#serviceskeycloaksettingshostname).

> **Note:** If you're migrating an old Wildfly based Keycloak instance and want to keep compatibility with your current clients, you'll likely want to set [`services.keycloak.settings.http-relative-path`](../../../../nixos-options/services/keycloak.md#serviceskeycloaksettingshttp-relative-path) to `/auth`. See the option description for more details.

[`services.keycloak.settings.hostname-backchannel-dynamic`](../../../../nixos-options/services/keycloak.md#serviceskeycloaksettingshostname-backchannel-dynamic) Keycloak has the capability to offer a separate URL for backchannel requests, enabling internal communication while maintaining the use of a public URL for frontchannel requests. Moreover, the backchannel is dynamically resolved based on incoming headers endpoint.

For more information on hostname configuration, see the [Hostname section of the Keycloak Server Installation and Configuration Guide](https://www.keycloak.org/server/hostname).

## Setting up TLS/SSL

By default, Keycloak won't accept unsecured HTTP connections originating from outside its local network.

HTTPS support requires a TLS/SSL certificate and a private key, both [PEM formatted](https://en.wikipedia.org/wiki/Privacy-Enhanced_Mail). Their paths should be set through [`services.keycloak.sslCertificate`](../../../../nixos-options/services/keycloak.md#serviceskeycloaksslcertificate) and [`services.keycloak.sslCertificateKey`](../../../../nixos-options/services/keycloak.md#serviceskeycloaksslcertificatekey).

> **Warning:** The paths should be provided as a strings, not a Nix paths, since Nix paths are copied into the world readable Nix store.

## Themes

You can package custom themes and make them visible to Keycloak through [`services.keycloak.themes`](../../../../nixos-options/services/keycloak.md#serviceskeycloakthemes). See the [Themes section of the Keycloak Server Development Guide](https://www.keycloak.org/docs/latest/server_development/#_themes) and the description of the aforementioned NixOS option for more information.

## Configuration file settings

Keycloak server configuration parameters can be set in [`services.keycloak.settings`](../../../../nixos-options/services/keycloak.md#serviceskeycloaksettings). These correspond directly to options in `conf/keycloak.conf`. Some of the most important parameters are documented as suboptions, the rest can be found in the [All configuration section of the Keycloak Server Installation and Configuration Guide](https://www.keycloak.org/server/all-config).

Options containing secret data should be set to an attribute set containing the attribute `_secret` - a string pointing to a file containing the value the option should be set to. See the description of [`services.keycloak.settings`](../../../../nixos-options/services/keycloak.md#serviceskeycloaksettings) for an example.

## Example configuration

A basic configuration with some custom settings could look like this:

```nix
{
  services.keycloak = {
    enable = true;
    settings = {
      hostname = "keycloak.example.com";
    };
    initialAdminPassword = "e6Wcm0RrtegMEHl"; # change on first login
    sslCertificate = "/run/keys/ssl_cert";
    sslCertificateKey = "/run/keys/ssl_key";
  };
}
```
