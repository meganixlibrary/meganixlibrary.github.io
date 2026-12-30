---
title: "security.ipa"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.ipa"
license: "MIT"
options: 16
---

# security.ipa

## `security.ipa.enable`

Whether to enable FreeIPA domain integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.backupServers`

A list of backup servers for SSSD to resolve against in case `security.ipa.server` is unavailable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "ipa-backup.example.com"
]
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.basedn`

Base DN to use when performing LDAP operations.

**Type:** `string`

**Example:**

```nix
"dc=example,dc=com"
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.cacheCredentials`

Whether to cache credentials.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.certificate`

IPA server CA certificate.

Use `nix-prefetch-url http://$server/ipa/config/ca.crt` to obtain the file and the hash.

**Type:** `package`

**Example:**

```nix
pkgs.fetchurl {
  url = "http://ipa.example.com/ipa/config/ca.crt";
  hash = lib.fakeHash;
};
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.chromiumSupport`

Whether to whitelist the FreeIPA domain in Chromium.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.domain`

Domain of the IPA server.

**Type:** `string`

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.dyndns.enable`

Whether to enable FreeIPA automatic hostname updates.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.dyndns.interface`

Network interface to perform hostname updates through.

**Type:** `string`

**Default:**

```nix
"*"
```

**Example:**

```nix
"eth0"
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.ifpAllowedUids`

A list of users allowed to access the ifp dbus interface.

**Type:** `list of string`

**Default:**

```nix
[
  "root"
]
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.ipaHostname`

Fully-qualified hostname used to identify this host in the IPA domain.

**Type:** `string`

**Default:**

```nix
if config.networking.domain != null then config.networking.fqdn
else "${networking.hostName}.${security.ipa.domain}"
```

**Example:**

```nix
"myworkstation.example.com"
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.offlinePasswords`

Whether to store offline passwords when the server is down.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.realm`

Kerberos realm.

**Type:** `string`

**Example:**

```nix
"EXAMPLE.COM"
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.server`

IPA Server hostname.

**Type:** `string`

**Example:**

```nix
"ipa.example.com"
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.shells`

List of shells which binaries should be installed to /bin/\<name>.

FreeIPA typicly configures somesthing like /bin/bash into the users shell attribute.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [ bash zsh ];
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)

## `security.ipa.useAsTimeserver`

Whether to add the IPA server to the timeserver.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/ipa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/ipa.nix)
