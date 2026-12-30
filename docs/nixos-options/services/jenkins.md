---
title: "services.jenkins"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jenkins"
license: "MIT"
options: 23
---

# services.jenkins

## `services.jenkins.enable`

Whether to enable Jenkins, a continuous integration server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.package`

The jenkins package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jenkins
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.packages`

Packages to add to PATH for the jenkins process.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.stdenv
  pkgs.git
  pkgs.jdk25
  config.programs.ssh.package
  pkgs.nix
]
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.environment`

Additional environment variables to be passed to the jenkins process. As a base environment, jenkins receives NIX_PATH from [`environment.sessionVariables`](../environment.md#environmentsessionvariables), NIX_REMOTE is set to "daemon" and JENKINS_HOME is set to the value of [`services.jenkins.home`](#servicesjenkinshome). This option has precedence and can be used to override those mentioned variables.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.extraGroups`

List of extra groups that the "jenkins" user should be a part of.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "wheel"
  "dialout"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.extraJavaOptions`

Additional command line arguments to pass to the Java run time (as opposed to Jenkins).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-Xmx80m"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.extraOptions`

Additional command line arguments to pass to Jenkins.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--debug=9"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.group`

If the default user "jenkins" is configured then this is the primary group of that user.

**Type:** `string`

**Default:**

```nix
"jenkins"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.home`

The path to use as JENKINS_HOME. If the default user "jenkins" is configured then this is the home of the "jenkins" user.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/jenkins"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.javaPackage`

The jdk25 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jdk25
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.jobBuilder.enable`

Whether to enable the Jenkins Job Builder (JJB) service. It allows defining jobs for Jenkins in a declarative manner.

Jobs managed through the Jenkins WebUI (or by other means) are left unchanged.

Note that it really is declarative configuration; if you remove a previously defined job, the corresponding job directory will be deleted.

Please see the Jenkins Job Builder documentation for more info: <https://jenkins-job-builder.readthedocs.io/> .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/job-builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/job-builder.nix)

## `services.jenkins.jobBuilder.accessToken`

User token in Jenkins used to reload config. WARNING: This token will be world readable in the Nix store. To keep it secret, use the `accessTokenFile` option instead.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/job-builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/job-builder.nix)

## `services.jenkins.jobBuilder.accessTokenFile`

File containing the API token for the `accessUser` user.

**Type:** `string`

**Default:**

```nix
"${config.services.jenkins.home}/secrets/initialAdminPassword"
```

**Example:**

```nix
"/run/keys/jenkins-job-builder-access-token"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/job-builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/job-builder.nix)

## `services.jenkins.jobBuilder.accessUser`

User id in Jenkins used to reload config.

**Type:** `string`

**Default:**

```nix
"admin"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/job-builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/job-builder.nix)

## `services.jenkins.jobBuilder.jsonJobs`

Job descriptions for Jenkins Job Builder in JSON format.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  ''
    [ { "job":
        { "name": "jenkins-job-test-2",
          "builders": [ "shell": "echo 'Hello world!'" ]
        }
      }
    ]
  ''
]
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/job-builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/job-builder.nix)

## `services.jenkins.jobBuilder.nixJobs`

Job descriptions for Jenkins Job Builder in Nix format.

This is a trivial wrapper around jsonJobs, using builtins.toJSON behind the scene.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ { job =
    { name = "jenkins-job-test-3";
      builders = [
        { shell = "echo 'Hello world!'"; }
      ];
    };
  }
]
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/job-builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/job-builder.nix)

## `services.jenkins.jobBuilder.yamlJobs`

Job descriptions for Jenkins Job Builder in YAML format.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  - job:
      name: jenkins-job-test-1
      builders:
        - shell: echo 'Hello world!'
''
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/job-builder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/job-builder.nix)

## `services.jenkins.listenAddress`

Specifies the bind address on which the jenkins HTTP interface listens. The default is the wildcard address.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.plugins`

A set of plugins to activate. Note that this will completely remove and replace any previously installed plugins. If you have manually-installed plugins that you want to keep while using this module, set this option to `null`. You can generate this set with a tool such as `jenkinsPlugins2nix`.

**Type:** `null or (attribute set of package)`

**Default:**

```nix
null
```

**Example:**

```nix
import path/to/jenkinsPlugins2nix-generated-plugins.nix { inherit (pkgs) fetchurl stdenv; }
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.port`

Specifies port number on which the jenkins HTTP interface listens. The default is 8080.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.prefix`

Specifies a urlPrefix to use with jenkins. If the example /jenkins is given, the jenkins server will be accessible using localhost:8080/jenkins.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/jenkins"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.user`

User the jenkins server should execute under.

**Type:** `string`

**Default:**

```nix
"jenkins"
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)

## `services.jenkins.withCLI`

Whether to make the CLI available.

More info about the CLI available at [ https://www.jenkins.io/doc/book/managing/cli](https://www.jenkins.io/doc/book/managing/cli) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/jenkins/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/jenkins/default.nix)
