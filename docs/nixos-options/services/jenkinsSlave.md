---
title: "services.jenkinsSlave"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jenkinsSlave"
license: "MIT"
options: 5
---

# services.jenkinsSlave

## `services.jenkinsSlave.enable`

If true the system will be configured to work as a jenkins slave. If the system is also configured to work as a jenkins master then this has no effect. In progress: Currently only assures the jenkins user is configured.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/slave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/slave.nix)

## `services.jenkinsSlave.group`

If the default slave agent user "jenkins" is configured then this is the primary group of that user.

**Type:** `string`

**Default:**

```nix
"jenkins"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/slave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/slave.nix)

## `services.jenkinsSlave.home`

The path to use as JENKINS_HOME. If the default user "jenkins" is configured then this is the home of the "jenkins" user.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/jenkins"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/slave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/slave.nix)

## `services.jenkinsSlave.javaPackage`

The jdk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/slave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/slave.nix)

## `services.jenkinsSlave.user`

User the jenkins slave agent should execute under.

**Type:** `string`

**Default:**

```nix
"jenkins"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/slave.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/slave.nix)
