---
title: "services.sks"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sks"
license: "MIT"
options: 7
---

# services.sks

## `services.sks.enable`

Whether to enable SKS (synchronizing key server for OpenPGP) and start the database server. You need to create "\${dataDir}/dump/\*.gpg" for the initial import.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/sks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sks.nix)

## `services.sks.package`

The sks package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sks
```

**Declared in:** [nixos/modules/services/security/sks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sks.nix)

## `services.sks.dataDir`

Data directory (-basedir) for SKS, where the database and all configuration files are located (e.g. KDB, PTree, membership and sksconf).

**Type:** `absolute path`

**Default:**

```nix
"/var/db/sks"
```

**Example:**

```nix
"/var/lib/sks"
```

**Declared in:** [nixos/modules/services/security/sks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sks.nix)

## `services.sks.extraDbConfig`

Set contents of the files "KDB/DB_CONFIG" and "PTree/DB_CONFIG" within the \${dataDir} directory. This is used to configure options for the database for the sks key server.

Documentation of available options are available in the file named "sampleConfig/DB_CONFIG" in the following repository: https://bitbucket.org/skskeyserver/sks-keyserver/src

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/security/sks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sks.nix)

## `services.sks.hkpAddress`

Domain names, IPv4 and/or IPv6 addresses to listen on for HKP requests.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
  "::1"
]
```

**Declared in:** [nixos/modules/services/security/sks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sks.nix)

## `services.sks.hkpPort`

HKP port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
11371
```

**Declared in:** [nixos/modules/services/security/sks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sks.nix)

## `services.sks.webroot`

Source directory (will be symlinked, if not null) for the files the built-in webserver should serve. SKS (\${pkgs.sks.webSamples}) provides the following examples: "HTML5", "OpenPKG", and "XHTML+ES". The index file can be named index.html, index.htm, index.xhtm, or index.xhtml. Files with the extensions .css, .es, .js, .jpg, .jpeg, .png, or .gif are supported. Subdirectories and filenames with anything other than alphanumeric characters and the '.' character will be ignored.

**Type:** `null or absolute path`

**Default:**

```nix
"${package.webSamples}/OpenPKG"
```

**Declared in:** [nixos/modules/services/security/sks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sks.nix)
