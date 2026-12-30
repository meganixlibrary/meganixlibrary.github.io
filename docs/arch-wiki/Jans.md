---
title: "Jans"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Jans"
license: "GFDL-1.3-or-later"
categories: ["Authentication"]
revision: 827269
updated: "2025-02-17"
---

# Jans

[Janssen Project](https://github.com/JanssenProject/jans) is an open source digital identity platform that provides an OAuth Authorization Server and a certified OpenID Connect Provider. It is an alternative to [Keycloak](Keycloak.md).

## Jans Auth Server

A very complete Java OAuth Authorization Server and a certified OpenID Connect Provider.

### Installation

Install [jans-auth-server](https://aur.archlinux.org/packages/jans-auth-server/) (AUR)

### Configuration

Jans supports several Database backends [LDAP](OpenLDAP.md), Couchbase. [PostgreSQL](PostgreSQL.md), [MySQL](MySQL.md) and Spanner.

Edit `/etc/jans/conf/jans.properties` and set `persistence.type` accordingly.

To create configuration, execute:

```
# /usr/share/jans/bin/generate_config.sh auth example.org:8080
```

#### LDAP

The best support is for [OpenDJ](OpenDJ.md), but you might be able to use [OpenLDAP](OpenLDAP.md) as well.

Update `jans-ldap.properties` with your LDAP settings:

```
# sed -i "s|%(persistence_type)s|ldap|" /etc/jans/conf/jans.properties
# sed -i "s|%(ldap_binddn)s|cn=Directory Manager|" /etc/jans/conf/jans-ldap.properties
# sed -i "s|%(ldap_hostname)s:%(ldaps_port)s|127.0.0.1:1389|" /etc/jans/conf/jans-ldap.properties
# sed -i "s|useSSL: true|useSSL: false|" /etc/jans/conf/jans-ldap.properties
```

```
# sed -i "s|%(ldap_bind_encoded_pw)s|$(echo -n "YOUR_LDAP_PASSWORD_HERE" | openssl des-ede3-ecb -e -a -K $(cat "/etc/jans/conf/salt" | cut -d '=' -f 2 | xxd -p))|" /etc/jans/conf/jans-ldap.properties
```

Copy LDAP schema:

```
# cp /usr/share/jans/schema-opendj/101-jans.ldif /var/lib/opendj/config/schema/
```

Load generated config in LDAP:

```
#  opendj-ldapmodify -D "cn=Directory Manager" -p 1389 -w $PASSWORD /tmp/jansconfig/auth.ldif
```

### Web Server

#### Jetty

Install [jetty11](https://aur.archlinux.org/packages/jetty11/) (AUR)

Add necessary modules:

```
# java -jar /usr/share/jetty11/start.jar jetty.base=/etc/jetty11 --add-module=deploy,jsp,websocket-jakarta,logging-log4j2,http,console-capture
```

Install webapp:

```
# ln -sf /etc/jans/jetty/start.d/jans.ini /etc/jetty11/start.d/jans.ini
# ln -sf /etc/jans/jetty/webapps/jans-auth-server.xml /var/lib/jetty11/webapps/
# ln -sf /etc/jans/jetty/webapps/agama_web_resources.xml /var/lib/jetty11/webapps/
```

[Start/enable](Help/Reading.md#control-of-systemd-units) `jetty11.service`.

## Jans Config API

RESTful control plane for all Janssen components.

### Installation

Install [jans-config-api](https://aur.archlinux.org/packages/jans-config-api/) (AUR)

Available plugins:

- [jans-config-users](https://aur.archlinux.org/packages/jans-config-users/) (AUR)
- [jans-config-fido](https://aur.archlinux.org/packages/jans-config-fido/) (AUR)
- [jans-config-link](https://aur.archlinux.org/packages/jans-config-link/) (AUR)
- [jans-config-saml](https://aur.archlinux.org/packages/jans-config-saml/) (AUR)
- [jans-config-scim](https://aur.archlinux.org/packages/jans-config-scim/) (AUR)

### Configuration

Execute:

```
# /usr/share/jans/bin/generate_config.sh config example.org:8080
```

#### LDAP

```
#  opendj-ldapmodify -D "cn=Directory Manager" -p 1389 -w $PASSWORD /tmp/jansconfig/config-api.ldif
```

### Web Server

#### Jetty

Install webapp:

```
# ln -sf /etc/jans/jetty/webapps/jans-config-api.xml /var/lib/jetty11/webapps/
```

## Jans SCIM

SCIM JSON/REST API for user management, including associated FIDO devices.

### Installation

Install [jans-scim-server](https://aur.archlinux.org/packages/jans-scim-server/) (AUR) and [jans-config-scim](https://aur.archlinux.org/packages/jans-config-scim/) (AUR) for Jans Config API.

### Configuration

Execute:

```
# /usr/share/jans/bin/generate_config.sh scim example.org:8080
```

#### LDAP

```
#  opendj-ldapmodify -D "cn=Directory Manager" -p 1389 -w $PASSWORD /tmp/jansconfig/scim.ldif
```

### Web Server

#### Jetty

Install webapp:

```
# ln -sf /etc/jans/jetty/webapps/jans-scim.xml /var/lib/jetty11/webapps/
```

## Jans Text UI ("TUI")

Command-line and interactive configuration tools to help you correctly call the Config API.

### Installation

Install [jans-cli-tui](https://aur.archlinux.org/packages/jans-cli-tui/) (AUR)

### Configuration

Execute:

```
# /usr/share/jans/bin/generate_config.sh cli example.org:8080
```

#### LDAP

```
#  opendj-ldapmodify -D "cn=Directory Manager" -p 1389 -w $PASSWORD /tmp/jansconfig/cli.ldif
```

## Jans FIDO

Enables end-users to enroll and authenticate with passkeys and other FIDO authenticators.

### Installation

Install [jans-fido2](https://aur.archlinux.org/packages/jans-fido2/) (AUR) and [jans-config-fido](https://aur.archlinux.org/packages/jans-config-fido/) (AUR) for Jans Config API.

### Configuration

Execute:

```
# /usr/share/jans/bin/generate_config.sh fido2 example.org:8080
```

#### LDAP

```
#  opendj-ldapmodify -D "cn=Directory Manager" -p 1389 -w $PASSWORD /tmp/jansconfig/fido2.ldif
```

### Web Server

#### Jetty

Install webapp:

```
# ln -sf /etc/jans/jetty/webapps/jans-fido2.xml /var/lib/jetty11/webapps/
```

## Jans LDAP Link

A group of components that provide synchronization services to update the Janssen User Store from an external authoritative LDAP data source.

### Installation

Install [jans-link](https://aur.archlinux.org/packages/jans-link/) (AUR) and [jans-config-link](https://aur.archlinux.org/packages/jans-config-link/) (AUR) for Jans Config API.

### Configuration

Execute:

```
# /usr/share/jans/bin/generate_config.sh link
```

#### LDAP

```
#  opendj-ldapmodify -D "cn=Directory Manager" -p 1389 -w $PASSWORD /tmp/jansconfig/link.ldif
```

### Web Server

#### Jetty

Install webapp:

```
# ln -sf /etc/jans/jetty/webapps/jans-link.xml /var/lib/jetty11/webapps/
```

## Jans SAML

### Installation

Install [jans-config-saml](https://aur.archlinux.org/packages/jans-config-saml/) (AUR) for Jans Config API.

### Configuration

Execute:

```
# /usr/share/jans/bin/generate_config.sh saml keycloak.example.org
```

#### LDAP

```
#  opendj-ldapmodify -D "cn=Directory Manager" -p 1389 -w $PASSWORD /tmp/jansconfig/saml.ldif
```

## Jans Casa

Jans Casa is a self-service web portal for end-users to manage authentication and authorization preferences for their account in the Janssen server.

### Installation

Install [jans-casa](https://aur.archlinux.org/packages/jans-casa/) (AUR).

### Configuration

Execute:

```
# /usr/share/jans/bin/generate_config.sh casa example.org:8080
```

#### LDAP

```
#  opendj-ldapmodify -D "cn=Directory Manager" -p 1389 -w $PASSWORD /tmp/jansconfig/casa.ldif
```

### Web Server

#### Jetty

Add necessary modules:

```
# java -jar /usr/share/jetty11/start.jar jetty.base=/etc/jetty11 --add-module=deploy,jsp,websocket-jakarta,logging-log4j2,http,console-capture,cdi-decorate
```

Install webapp:

```
# ln -sf /etc/jans/jetty/webapps/casa.xml /var/lib/jetty11/webapps/
# ln -sf /etc/jans/jetty/webapps/jans-casa_web_resources.xml /var/lib/jetty11/webapps/
```

## See also

- [Janssen Project Documentation](https://docs.jans.io/)
