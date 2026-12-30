---
title: "services.biboumi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.biboumi"
license: "MIT"
options: 18
---

# services.biboumi

## `services.biboumi.enable`

Whether to enable the Biboumi XMPP gateway to IRC.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.package`

The biboumi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.biboumi
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.credentialsFile`

Path to a configuration file to be merged with the settings. Beware not to surround "=" with spaces when setting biboumi's options in this file. Useful to merge a file which is better kept out of the Nix store because it contains sensible data like [password](#servicesbiboumisettingspassword).

**Type:** `absolute path`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/run/keys/biboumi.cfg"
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.openFirewall`

Whether to enable opening of the identd port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings`

See [biboumi 9.0](https://doc.biboumi.louiz.org/9.0/admin.html#configuration)

for documentation.

**Type:** `open submodule of settings option`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.admin`

The bare JID of the gateway administrator. This JID will have more privileges than other standard users, for example some administration ad-hoc commands will only be available to that JID.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "admin@example.org"
]
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.ca_file`

Specifies which file should be used as the list of trusted CA when negotiating a TLS session.

**Type:** `absolute path`

**Default:**

```nix
config.security.pki.caBundle
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.db_name`

The name of the database to use.

Set it to null and use [credentialsFile](#servicesbiboumicredentialsfile) if you do not want this connection string to go into the Nix store.

**Type:** `null or absolute path or string`

**Default:**

```nix
"/var/lib/biboumi/biboumi.sqlite"
```

**Example:**

```nix
"postgresql://user:secret@localhost"
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.hostname`

The hostname served by the XMPP gateway. This domain must be configured in the XMPP server as an external component.

**Type:** `string`

**Example:**

```nix
"biboumi.example.org"
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.identd_port`

The TCP port on which to listen for identd queries.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
113
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.log_level`

Indicate what type of log messages to write in the logs. 0 is debug, 1 is info, 2 is warning, 3 is error.

**Type:** `integer between 0 and 3 (both inclusive)`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.password`

The password used to authenticate the XMPP component to your XMPP server. This password must be configured in the XMPP server, associated with the external component on [hostname](#servicesbiboumisettingshostname).

Set it to null and use [credentialsFile](#servicesbiboumicredentialsfile) if you do not want this password to go into the Nix store.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.persistent_by_default`

Whether all rooms will be persistent by default: the value of the “persistent” option in the global configuration of each user will be “true”, but the value of each individual room will still default to false. This means that a user just needs to change the global “persistent” configuration option to false in order to override this.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.policy_directory`

A directory that should contain the policy files, used to customize Botan’s behaviour when negotiating the TLS connections with the IRC servers.

**Type:** `absolute path`

**Default:**

```nix
"${pkgs.biboumi}/etc/biboumi"
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.port`

The TCP port to use to connect to the local XMPP component.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5347
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.realname_customization`

Whether the users will be able to use the ad-hoc commands that lets them configure their realname and username.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.realname_from_jid`

Whether the realname and username of each biboumi user will be extracted from their JID. Otherwise they will be set to the nick they used to connect to the IRC server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)

## `services.biboumi.settings.xmpp_server_ip`

The IP address to connect to the XMPP server on. The connection to the XMPP server is unencrypted, so the biboumi instance and the server should normally be on the same host.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/biboumi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/biboumi.nix)
