---
title: "programs.gradle"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gradle.html"
license: "MIT"
options: 7
---

# programs.gradle

## `programs.gradle.enable`

Whether to enable Gradle Build Tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gradle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gradle.nix)

## `programs.gradle.package`

The gradle package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.gradle
```

**Example:**

```nix
pkgs.gradle_9
```

**Declared in:** [home-manager/modules/programs/gradle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gradle.nix)

## `programs.gradle.home`

The Gradle home directory, relative to [`home.homeDirectory`](../home.md#homehomedirectory) unless it is an absolute path.

If set, the `GRADLE_USER_HOME` environment variable will be set accordingly. This defaults to `${config.xdg.dataHome}/gradle` when [`home.preferXdgDirectories`](../home.md#homepreferxdgdirectories) is enabled and [`home.stateVersion`](../home.md#homestateversion) is at least 26.11. Otherwise, it defaults to `.gradle`.

**Type:** `string`

**Default:**

```nix
if config.home.preferXdgDirectories && lib.versionAtLeast config.home.stateVersion "26.11" then
  lib.removePrefix
    "${config.home.homeDirectory}/"
    "${config.xdg.dataHome}/gradle"
else
  ".gradle"
```

**Declared in:** [home-manager/modules/programs/gradle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gradle.nix)

## `programs.gradle.initScripts`

Definition of init scripts to link into the Gradle home directory.

For more information about init scripts, including naming conventions see https://docs.gradle.org/current/userguide/init_scripts.html.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "maven-local.gradle".text = ''
      allProject {
        repositories {
          mavenLocal()
        }
      }
  '';
  "another.init.gradle.kts".source = ./another.init.gradle.kts;
}
```

**Declared in:** [home-manager/modules/programs/gradle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gradle.nix)

## `programs.gradle.initScripts.<name>.source`

Path of the init script file. If `text` is non-null then this option will automatically point to a file containing that text.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/programs/gradle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gradle.nix)

## `programs.gradle.initScripts.<name>.text`

Text of the init script file. if this option is null then `source` must be set.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gradle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gradle.nix)

## `programs.gradle.settings`

Key value pairs to write to `gradle.properties` in the Gradle home directory.

**Type:** `open submodule of attribute set of (string, package, bool, int or float)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "org.gradle.caching" = true;
  "org.gradle.parallel" = true;
  "org.gradle.jvmargs" = "-XX:MaxMetaspaceSize=384m";
  "org.gradle.home" = pkgs.jdk17;
};
```

**Declared in:** [home-manager/modules/programs/gradle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gradle.nix)
