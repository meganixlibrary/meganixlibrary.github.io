---
title: "services.nexus"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nexus"
license: "MIT"
options: 9
---

# services.nexus

## `services.nexus.enable`

Whether to enable Sonatype Nexus3 OSS service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)

## `services.nexus.package`

The nexus package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nexus
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)

## `services.nexus.group`

Group which runs Nexus3.

**Type:** `string`

**Default:**

```nix
"nexus"
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)

## `services.nexus.home`

Home directory of the Nexus3 instance.

**Type:** `string`

**Default:**

```nix
"/var/lib/sonatype-work"
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)

## `services.nexus.jdkPackage`

The openjdk8 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openjdk8
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)

## `services.nexus.jvmOpts`

Options for the JVM written to `nexus.jvmopts`. Please refer to the docs (https://help.sonatype.com/repomanager3/installation/configuring-the-runtime-environment) for further information.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  -Xms1200M
  -Xmx1200M
  -XX:MaxDirectMemorySize=2G
  -XX:+UnlockDiagnosticVMOptions
  -XX:+UnsyncloadClass
  -XX:+LogVMOutput
  -XX:LogFile=${home}/nexus3/log/jvm.log
  -XX:-OmitStackTraceInFastThrow
  -Djava.net.preferIPv4Stack=true
  -Dkaraf.home=${package}
  -Dkaraf.base=${package}
  -Dkaraf.etc=${package}/etc/karaf
  -Djava.util.logging.config.file=${package}/etc/karaf/java.util.logging.properties
  -Dkaraf.data=${home}/nexus3
  -Djava.io.tmpdir=${home}/nexus3/tmp
  -Dkaraf.startLocalConsole=false
  -Djava.endorsed.dirs=${package}/lib/endorsed
''
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)

## `services.nexus.listenAddress`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)

## `services.nexus.listenPort`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8081
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)

## `services.nexus.user`

User which runs Nexus3.

**Type:** `string`

**Default:**

```nix
"nexus"
```

**Declared in:** [nixos/modules/services/web-apps/nexus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nexus.nix)
