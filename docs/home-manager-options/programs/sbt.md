---
title: "programs.sbt"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sbt.html"
license: "MIT"
options: 14
---

# programs.sbt

## `programs.sbt.enable`

Whether to enable sbt.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.package`

The sbt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sbt
```

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.baseUserConfigPath`

Where the sbt configuration files should be located, relative `HOME`.

**Type:** `string`

**Default:**

```nix
".sbt"
```

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.credentials`

A list of credentials to define in the sbt configuration directory.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    host = "example.com";
    passwordCommand = "pass show sbt/user@example.com";
    realm = "Sonatype Nexus Repository Manager";
    user = "user";
  }
]
```

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.credentials.*.host`

The hostname of the repository you're authenticating to.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.credentials.*.passwordCommand`

The command that provides the password or authentication token for the repository.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.credentials.*.realm`

The realm of the repository you're authenticating to.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.credentials.*.user`

The user you're using to authenticate.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.plugins`

A list of plugins to place in the sbt configuration directory.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    artifact = "sbt-dependency-graph";
    org = "net.virtual-void";
    version = "0.10.0-RC1";
  }
  {
    artifact = "sbt-project-graph";
    org = "com.dwijnand";
    version = "0.4.0";
  }
]
```

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.plugins.*.artifact`

The name of the artifact.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.plugins.*.org`

The organization the artifact is published under.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.plugins.*.version`

The version of the plugin.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.pluginsExtra`

A list of extra commands to put in plugins conf file. Use it in last resort when you can't use the `plugins` option.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "addDependencyTreePlugin"
]
```

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)

## `programs.sbt.repositories`

A list of repositories to use when resolving dependencies. Defined as a list of pre-defined repository or custom repository as a set of name to URL. The list will be used populate the `~/.sbt/repositories` file in the order specified.

Pre-defined repositories must be one of `local`, `maven-local`, `maven-central`.

Custom repositories are defined as `{ name-of-repo = "https://url.to.repo.com"}`.

See <https://www.scala-sbt.org/1.x/docs/Launcher-Configuration.html#3.+Repositories+Section> about this configuration section and <https://www.scala-sbt.org/1.x/docs/Proxy-Repositories.html> to read about proxy repositories.

**Type:** `list of (one of "local", "maven-central", "maven-local" or attribute set of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "local"
  { my-ivy-proxy-releases = "http://repo.company.com/ivy-releases/, [organization]/[module]/(scala_[scalaVersion]/)(sbt_[sbtVersion]/)[revision]/[type]s/[artifact](-[classifier]).[ext]" }
  { my-maven-proxy-releases = "http://repo.company.com/maven-releases/" }
  "maven-central"
]
```

**Declared in:** [home-manager/modules/programs/sbt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sbt.nix)
