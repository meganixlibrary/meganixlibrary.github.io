---
title: "services.tomcat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tomcat"
license: "MIT"
options: 25
---

# services.tomcat

## `services.tomcat.enable`

Whether to enable Apache Tomcat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.package`

The tomcat9 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tomcat9
```

**Example:**

```nix
tomcat10
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.axis2.enable`

Whether to enable Apache Axis2 container.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.axis2.services`

List containing AAR files or directories with AAR files which are web services to be deployed on Axis2

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.baseDir`

Location where Tomcat stores configuration files, web applications and logfiles. Note that it is partially cleared on each service startup if `purifyOnStart` is enabled.

**Type:** `absolute path`

**Default:**

```nix
"/var/tomcat"
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.catalinaOpts`

Parameters to pass to the Java Virtual Machine which spawns the Catalina servlet container

**Type:** `(list of string) or string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.commonLibs`

List containing JAR files or directories with JAR files which are libraries shared by the web applications and the servlet container

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.extraConfigFiles`

Extra configuration files to pull into the tomcat conf directory

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.extraEnvironment`

Environment Variables to pass to the tomcat service

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "ENVIRONMENT=production"
]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.extraGroups`

Defines extra groups to which the tomcat user belongs.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "users"
]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.group`

Group account under which Apache Tomcat runs.

**Type:** `string`

**Default:**

```nix
"tomcat"
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.javaOpts`

Parameters to pass to the Java Virtual Machine which spawns Apache Tomcat

**Type:** `(list of string) or string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.jdk`

The jdk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.logDirs`

Directories to create in baseDir/logs/

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.logPerVirtualHost`

Whether to enable logging per virtual host.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.port`

The TCP port Tomcat should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.purifyOnStart`

On startup, the `baseDir` directory is populated with various files, subdirectories and symlinks. If this option is enabled, these items (except for the `logs` and `work` subdirectories) are first removed. This prevents interference from remainders of an old configuration (libraries, webapps, etc.), so it's recommended to enable this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.serverXml`

Verbatim server.xml configuration. This is mutually exclusive with the virtualHosts options.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.sharedLibs`

List containing JAR files or directories with JAR files which are libraries shared by the web applications

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.user`

User account under which Apache Tomcat runs.

**Type:** `string`

**Default:**

```nix
"tomcat"
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.virtualHosts`

List consisting of a virtual host name and a list of web applications to deploy on each virtual host

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.virtualHosts.*.aliases`

aliases of the virtualhost

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.virtualHosts.*.name`

name of the virtualhost

**Type:** `string`

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.virtualHosts.*.webapps`

List containing web application WAR files and/or directories containing web applications and configuration files for the virtual host.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)

## `services.tomcat.webapps`

List containing WAR files or directories with WAR files which are web applications to be deployed on Tomcat

**Type:** `list of absolute path`

**Default:**

```nix
[ config.services.tomcat.package.webapps ]
```

**Declared in:** [nixos/modules/services/web-servers/tomcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tomcat.nix)
