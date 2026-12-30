---
title: "services.jboss"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jboss"
license: "MIT"
options: 8
---

# services.jboss

## `services.jboss.enable`

Whether to enable JBoss. WARNING : this package is outdated and is known to have vulnerabilities.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/jboss/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/jboss/default.nix)

## `services.jboss.deployDir`

Location of the deployment files

**Type:** `string`

**Default:**

```nix
"/nix/var/nix/profiles/default/server/default/deploy/"
```

**Declared in:** [nixos/modules/services/web-servers/jboss/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/jboss/default.nix)

## `services.jboss.libUrl`

Location where the shared library JARs are stored

**Type:** `string`

**Default:**

```nix
"file:///nix/var/nix/profiles/default/server/default/lib"
```

**Declared in:** [nixos/modules/services/web-servers/jboss/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/jboss/default.nix)

## `services.jboss.logDir`

Location of the logfile directory of JBoss

**Type:** `string`

**Default:**

```nix
"/var/log/jboss"
```

**Declared in:** [nixos/modules/services/web-servers/jboss/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/jboss/default.nix)

## `services.jboss.serverDir`

Location of the server instance files

**Type:** `string`

**Default:**

```nix
"/var/jboss/server"
```

**Declared in:** [nixos/modules/services/web-servers/jboss/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/jboss/default.nix)

## `services.jboss.tempDir`

Location where JBoss stores its temp files

**Type:** `string`

**Default:**

```nix
"/tmp"
```

**Declared in:** [nixos/modules/services/web-servers/jboss/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/jboss/default.nix)

## `services.jboss.useJK`

Whether to use to connector to the Apache HTTP server

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/jboss/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/jboss/default.nix)

## `services.jboss.user`

User account under which jboss runs.

**Type:** `string`

**Default:**

```nix
"nobody"
```

**Declared in:** [nixos/modules/services/web-servers/jboss/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/jboss/default.nix)
