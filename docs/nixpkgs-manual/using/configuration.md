---
title: "Global configuration"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#chap-packageconfig"
license: "MIT"
---

# Global configuration

Nix comes with certain defaults about which packages can and cannot be installed, based on a package's metadata. By default, Nix will prevent installation if any of the following criteria are true:

- The package is thought to be broken, and has had its `meta.broken` set to `true`.

- The package isn't intended to run on the given system, as none of its `meta.platforms` match the given system.

- The package's `meta.license` is set to a license which is considered to be unfree.

- The package has known security vulnerabilities but has not or can not be updated for some reason, and a list of issues has been entered into the package's `meta.knownVulnerabilities`.

- There are problems for packages which must be acknowledged, e.g. deprecation notices.

Each of these criteria can be altered in the Nixpkgs configuration.

> **Note:** All this is checked during evaluation already, and the check includes any package that is evaluated. In particular, all build-time dependencies are checked.

A user's Nixpkgs configuration is stored in a user-specific configuration file located at `~/.config/nixpkgs/config.nix`. For example:

```nix
{ allowUnfree = true; }
```

> **Caution:** Unfree software is not tested or built in Nixpkgs continuous integration, and therefore not cached. Most unfree licenses prohibit either executing or distributing the software.

The `NIXPKGS_CONFIG` environment variable can override the configuration file location. Nixpkgs resolves the config in this order:

1.  `$NIXPKGS_CONFIG`, if set and the file exists.
2.  `~/.config/nixpkgs/config.nix`, if it exists.
3.  `~/.nixpkgs/config.nix` (legacy), if it exists.
4.  Empty configuration.

On NixOS, `NIXPKGS_CONFIG` points to `/etc/nix/nixpkgs-config.nix` system-wide. Drop a file there to apply configuration to `nix-env`, `nix-shell`, and other user-level commands. NixOS does not create this file. The [`nixpkgs.config`](../../nixos-options/nixpkgs.md#nixpkgsconfig) option does not affect `nix-env`, `nix-shell`, or other user-level commands.

This lookup applies to non-flake usage like channels and `<nixpkgs>`. Flakes ignore it; pass `config` directly when importing `nixpkgs`.

## Installing broken packages

There are several ways to try compiling a package which has been marked as broken.

- For allowing the build of a broken package once, you can use an environment variable for a single invocation of the nix tools:

  ```ShellSession
  $ export NIXPKGS_ALLOW_BROKEN=1
  ```

- For permanently allowing broken packages with a specific name to be built, you may add a corresponding `problems.handlers` to your user's configuration file, for example:

  ```nix
  {
    problems.handlers.hello.broken = "warn"; # or "ignore"
  }
  ```

- For permanently allowing all broken packages to be built, you may add `allowBroken = true;` to your user's configuration file, like this:

  ```nix
  { allowBroken = true; }
  ```

## Installing packages on unsupported systems

There are also two ways to try compiling a package which has been marked as unsupported for the given system.

- For allowing the build of an unsupported package once, you can use an environment variable for a single invocation of the nix tools:

  ```ShellSession
  $ export NIXPKGS_ALLOW_UNSUPPORTED_SYSTEM=1
  ```

- For permanently allowing unsupported packages to be built, you may add `allowUnsupportedSystem = true;` to your user's configuration file, like this:

  ```nix
  { allowUnsupportedSystem = true; }
  ```

The difference between a package being unsupported on some system and being broken is admittedly a bit fuzzy. If a program *ought* to work on a certain platform, but doesn't, the platform should be included in `meta.platforms`, but marked as broken with e.g. `meta.broken = !hostPlatform.isWindows`. Of course, this begs the question of what "ought" means exactly. That is left to the package maintainer.

## Installing unfree packages

All users of Nixpkgs are free software users, and many users (and developers) of Nixpkgs want to limit and tightly control their exposure to unfree software. At the same time, many users need (or want) to run some specific pieces of proprietary software. Nixpkgs includes some expressions for unfree software packages. By default unfree software cannot be installed and doesn’t show up in searches.

There are several ways to tweak how Nix handles a package which has been marked as unfree.

- To temporarily allow all unfree packages, you can use an environment variable for a single invocation of the nix tools:

  ```ShellSession
  $ export NIXPKGS_ALLOW_UNFREE=1
  ```

- To allow specific unfree packages, add their names to your Nixpkgs configuration file:

  ```nix
  {
    allowUnfreePackages = [
      "fence"
      "roon-server"
      "vscode"
    ];
  }
  ```

  `allowUnfreePackages` permits the listed unfree packages.

  In NixOS modules, lists set through `nixpkgs.config.allowUnfreePackages` merge additively across modules. Declare your unfree exceptions in the same modules that triggered them.

  To allow unfree packages programmatically:

  ```nix
  { lib, ... }:
  {
    allowUnfreePredicate = pkg: lib.hasPrefix "roon" (lib.getName pkg);
  }
  ```

  This permits packages such as `roon-bridge` and `roon-server`.

  To combine the list and predicate, set both options:

  ```nix
  { lib, ... }:
  {
    allowUnfreePackages = [
      "fence"
      "vscode"
    ];
    allowUnfreePredicate = pkg: lib.hasPrefix "roon" (lib.getName pkg);
  }
  ```

  This permits unfree packages that match either option.

- It is also possible to allow and block licenses that are specifically acceptable or not acceptable, using `allowlistedLicenses` and `blocklistedLicenses`, respectively.

  The following example configuration allowlists the licenses `amd` and `wtfpl`:

  ```nix
  {
    allowlistedLicenses = with lib.licenses; [
      amd
      wtfpl
    ];
  }
  ```

  The following example configuration blocklists the `gpl3Only` and `agpl3Only` licenses:

  ```nix
  {
    blocklistedLicenses = with lib.licenses; [
      agpl3Only
      gpl3Only
    ];
  }
  ```

  Note that `allowlistedLicenses` only applies to unfree licenses unless `allowUnfree` is enabled. It is not a generic allowlist for all types of licenses. `blocklistedLicenses` applies to all licenses.

A complete list of licenses can be found in the file [`nixpkgs/lib/licenses/licenses.nix`](https://github.com/NixOS/nixpkgs/blob/master/lib/licenses/licenses.nix) of the nixpkgs tree.

## Installing insecure packages

There are several ways to tweak how Nix handles a package which has been marked as insecure.

- To temporarily allow all insecure packages, you can use an environment variable for a single invocation of the nix tools:

  ```ShellSession
  $ export NIXPKGS_ALLOW_INSECURE=1
  ```

- It is possible to permanently allow individual insecure packages, while still blocking other insecure packages by default using the `permittedInsecurePackages` configuration option in the user configuration file.

  The following example configuration permits the installation of the hypothetically insecure package `hello`, version `1.2.3`:

  ```nix
  { permittedInsecurePackages = [ "hello-1.2.3" ]; }
  ```

- It is also possible to create a custom policy around which insecure packages to allow and deny, by overriding the `allowInsecurePredicate` configuration option.

  The `allowInsecurePredicate` option is a function which accepts a package and returns a boolean, much like `allowUnfreePredicate`.

  The following configuration example allows any version of the `ovftool` package:

  ```nix
  { allowInsecurePredicate = pkg: builtins.elem (lib.getName pkg) [ "ovftool" ]; }
  ```

  Note that `permittedInsecurePackages` is only checked if `allowInsecurePredicate` is not specified.

## Packages with problems

A package may have several problems associated with it. These can be either manually declared in `meta.problems`, or automatically generated from its other `meta` attributes. Each problem has a name, a "kind", a message, and optionally a list of URLs. Not all kinds can be manually specified in `meta.problems`, and some kinds can exist only up to once per package. Currently, the following problem kinds are known (with more reserved to be added in the future):

- "removal": The package is planned to be removed some time in the future. Unique.
- "deprecated": The package relies on software which has reached its end of life.
- "maintainerless": Automatically generated for packages with `meta.maintainers == []`. Unique, not manually specifiable.
- "broken": Automatically generated for packages with `meta.broken = true`.

Each problem has a handler that deals with it, which can be one of "error", "warn" or "ignore". "error" will disallow evaluating a package, while "warn" will simply print a message to the log.

The handler for problems can be specified using `config.problems.handlers.${packageName}.${problemName} = "${handler}";`.

There is also the possibility to specify some generic matchers, which can set a handler for more than a specific problem of a specific package. This works through the `config.problems.matchers` option:

```nix
{
  problems.matchers = [
    # Fail to build any packages which are about to be removed anyway
    {
      kind = "removal";
      handler = "error";
    }

    # Get warnings when using packages with no declared maintainers
    {
      kind = "maintainerless";
      handler = "warn";
    }

    # You deeply care about this package and want to absolutely know when it has any problems
    {
      package = "hello";
      handler = "error";
    }
  ];
}
```

Matchers can match one or more of package name, problem name or problem kind. If multiple conditions are present, all must be met to match. If multiple matchers match a problem, then the highest severity handler will be chosen. The current default value contains `{ kind = "removal"; handler = "warn"; }`, meaning that people will be notified about package removals in advance.

Package names for both `problems.handlers` and `problems.matchers` are taken from `lib.getName`, which looks at the `pname` first and falls back to extracting the "pname" part from the `name` attribute.

## Modify packages via `packageOverrides`

You can define a function called `packageOverrides` in your local `~/.config/nixpkgs/config.nix` to override Nix packages. It must be a function that takes pkgs as an argument and returns a modified set of packages.

```nix
{
  packageOverrides = pkgs: rec {
    foo = pkgs.foo.override {
      # ...
    };
  };
}
```

## `config` Options Reference

The following attributes can be passed in [`config`](configuration.md).

### `enableCudaDriverCompat`

Whether to enable the cuda_compat package which provides user mode backports of newer kernel mode driver functionality. Only enable this if your host driver is older than the driver provided by the default cudaPackages package set.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `enableParallelBuildingByDefault`

Whether to set `enableParallelBuilding` to true by default while building nixpkgs packages. Changing the default may cause a mass rebuild.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `allowAliases`

Whether to expose old attribute names for compatibility.

The recommended setting is to enable this, as it improves backward compatibility, easing updates.

The only reason to disable aliases is for continuous integration purposes. For instance, Nixpkgs should not depend on aliases in its internal code. Projects that aren't Nixpkgs should be cautious of instantly removing all usages of aliases, as migrating too soon can break compatibility with the stable Nixpkgs releases.

*Type:* boolean

*Default:*

```nix
true
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `allowBroken`

Whether to allow broken packages.

See [Installing broken packages](configuration.md#installing-broken-packages) in the NixOS manual.

*Type:* boolean

*Default:*

```nix
false || builtins.getEnv "NIXPKGS_ALLOW_BROKEN" == "1"
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `allowDeprecatedx86_64Darwin`

Set to `"force"` to allow evaluating for the `x86_64-darwin` platform despite its deprecation in Nixpkgs 26.11.

This is not expected to function, and Hydra will not build binaries for the platform. It is provided only as an escape hatch for custom setups, and comes with no support.

See the [release notes](../release-notes/rl-2611.md#backward-incompatibilities) for more information.

*Type:* boolean or value "force" (singular enum)

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `allowUnfree`

Whether to allow unfree packages.

See [Installing unfree packages](configuration.md#installing-unfree-packages) in the NixOS manual.

*Type:* boolean

*Default:*

```nix
false || builtins.getEnv "NIXPKGS_ALLOW_UNFREE" == "1"
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `allowUnfreePackages`

Allows specific unfree packages to be used.

This option composes with `nixpkgs.config.allowUnfreePredicate` by also allowing the listed package names.

Unlike `nixpkgs.config.allowUnfreePredicate`, this option merges additively, similar to `environment.systemPackages`. This enables defining allowed unfree packages in multiple modules, close to where they are used.

This avoids the need to centralize all unfree package declarations or globally enable unfree packages via `nixpkgs.config.allowUnfree = true`.

*Type:* list of string

*Default:*

```nix
[ ]
```

*Example:*

```nix
[
  "ut1999"
]
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `allowUnsupportedSystem`

Whether to allow unsupported packages.

See [Installing packages on unsupported systems](configuration.md#installing-packages-on-unsupported-systems) in the NixOS manual.

*Type:* boolean

*Default:*

```nix
false || builtins.getEnv "NIXPKGS_ALLOW_UNSUPPORTED_SYSTEM" == "1"
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `allowVariants`

Whether to expose the nixpkgs variants.

Variants are instances of the current nixpkgs instance with different stdenvs or other applied options. This allows for using different toolchains, libcs, or global build changes across nixpkgs. Disabling can ensure nixpkgs is only building for the platform which you specified.

*Type:* boolean

*Default:*

```nix
true
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `attrPathsDisallowedForInternalUse.*.attrPath`

Attribute path to disallow.

*Type:* list of string

*Default:*

```nix
[ ]
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `attrPathsDisallowedForInternalUse.*.reason`

Reason for it being disallowed.

*Type:* null or string

*Default:*

```nix
null
```

*Example:*

```nix
"it's dangerous."
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `checkMeta`

Whether to check that the `meta` attribute of derivations are correct during evaluation time.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `configurePlatformsByDefault`

Whether to set `configurePlatforms` to `["build" "host"]` by default while building nixpkgs packages. Changing the default may cause a mass rebuild.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `contentAddressedByDefault`

Whether to set `__contentAddressed` to true by default while building nixpkgs packages. Changing the default may cause a mass rebuild.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `cudaCapabilities`

A list of CUDA capabilities to build for.

Packages may use this option to control device code generation to take advantage of architecture-specific functionality, speed up compile times by producing less device code, or slim package closures.

For example, you can build for Ada Lovelace GPUs with `cudaCapabilities = [ "8.9" ];`.

If not provided, the default value is calculated per-package set, derived from a list of GPUs supported by that CUDA version.

See the [CUDA section](../languages-frameworks/cuda.md) in the Nixpkgs manual for more information.

*Type:* list of string

*Default:*

```nix
[ ]
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `cudaForwardCompat`

Whether to enable PTX support for future hardware.

When enabled, packages will include PTX code that can be JIT-compiled for GPUs newer than those explicitly targeted by `cudaCapabilities`.

*Type:* boolean

*Default:*

```nix
true
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `cudaSupport`

Whether to build packages with CUDA support by default while building nixpkgs packages. Changing the default may cause a mass rebuild.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `doCheckByDefault`

Whether to run `checkPhase` by default while building nixpkgs packages. Changing the default may cause a mass rebuild.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `fetchedSourceNameDefault`

This controls the default derivation `name` attribute set by the `fetch*` (`fetchzip`, `fetchFromGitHub`, etc) functions.

Possible values and the resulting `.name`:

- `"source"` -> `"source"`
- `"versioned"` -> `"${repo}-${rev}-source"`
- `"full"` -> `"${repo}-${rev}-${fetcherName}-source"`

The default `"source"` is the best choice for minimal rebuilds, it will ignore any non-hash changes (like branches being renamed, source URLs changing, etc) at the cost of `/nix/store` being easily cache-poisoned (see [NixOS/nix#969](https://github.com/NixOS/nix/issues/969)).

Setting this to `"versioned"` greatly helps with discoverability of sources in `/nix/store` and makes cache-poisoning of `/nix/store` much harder, at the cost of a single mass-rebuild for all `src` derivations, and an occasional rebuild when a source changes some of its non-hash attributes.

Setting this to `"full"` is similar to setting it to `"versioned"`, but the use of `fetcherName` in the derivation name will force a rebuild when `src` switches between `fetch*` functions, thus forcing `nix` to check new derivation's `outputHash`, which is useful for debugging.

Also, `"full"` is useful for easy collection and tracking of statistics of where the packages you use are hosted.

If you are a developer, you should probably set this to at least`"versioned"`.

Changing the default will cause a mass rebuild.

*Type:* one of "source", "versioned", "full"

*Default:*

```nix
"source"
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `gitConfig`

The default [git configuration](https://git-scm.com/docs/git-config#_variables) for all [`pkgs.fetchgit`](../build-helpers/fetchers.md#fetchgit) calls.

Among many other potential uses, this can be used to override URLs to point to local mirrors.

Changing this will not cause any rebuilds because `pkgs.fetchgit` produces a [fixed-output derivation](https://nix.dev/manual/nix/stable/glossary.html?highlight=fixed-output%20derivation#gloss-fixed-output-derivation).

To set the configuration file directly, use the [`gitConfigFile`](configuration.md#gitconfigfile) option instead.

To set the configuration file for individual calls, use `fetchgit { gitConfigFile = "..."; }`.

*Type:* attribute set of attribute set of anything

*Default:*

```nix
{ }
```

*Example:*

```nix
{
  url = {
    "https://my-github-mirror.local" = {
      insteadOf = [
        "https://github.com"
      ];
    };
  };
}
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `gitConfigFile`

A path to a [git configuration](https://git-scm.com/docs/git-config#_variables) file, to be used for all [`pkgs.fetchgit`](../build-helpers/fetchers.md#fetchgit) calls.

This overrides the [`gitConfig`](configuration.md#gitconfig) option, see its documentation for more details.

*Type:* null or absolute path

*Default:*

```nix
null
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `hashedMirrors`

The set of content-addressed/hashed mirror URLs used by [`pkgs.fetchurl`](../build-helpers/fetchers.md#fetchurl). In case `pkgs.fetchurl` can't download from the given URLs, it will try the hashed mirrors based on the expected output hash.

See [`copy-tarballs.pl`](https://github.com/NixOS/nixpkgs/blob/a2d829eaa7a455eaa3013c45f6431e705702dd46/maintainers/scripts/copy-tarballs.pl) for more details on how hashed mirrors are constructed.

*Type:* list of string

*Default:*

```nix
[
  "https://tarballs.nixos.org"
]
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `microsoftVisualStudioLicenseAccepted`

If the Microsoft Visual Studio license has been accepted.

Please read https://www.visualstudio.com/license-terms/mt644918/ and enable this config if you accept.

*Type:* boolean

*Default:*

```nix
false || builtins.getEnv "NIXPKGS_ALLOW_UNFREE" == "1"
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `npmRegistryOverrides`

The default npm registry overrides for all `fetchNpmDeps` calls, as an attribute set.

For each attribute, all files fetched from the host corresponding to the name will instead be fetched from the host (and sub-path) specified in the value.

For example, an override like `"registry.npmjs.org" = "my-mirror.local/registry.npmjs.org"` will replace a URL like `https://registry.npmjs.org/foo.tar.gz` with `https://my-mirror.local/registry.npmjs.org/foo.tar.gz`.

To set the string directly, see [`npmRegistryOverridesString`](configuration.md#npmregistryoverridesstring).

*Type:* attribute set of string

*Default:*

```nix
{ }
```

*Example:*

```nix
{
  "registry.npmjs.org" = "my-mirror.local/registry.npmjs.org";
}
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `npmRegistryOverridesString`

A string containing a string with a JSON representation of npm registry overrides for `fetchNpmDeps`.

This overrides the [`npmRegistryOverrides`](configuration.md#npmregistryoverrides) option, see its documentation for more details.

*Type:* string

*Default:*

```nix
"{}"
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `problems.handlers`

Specify how to handle packages with problems. Each key has the format `packageName.problemName`, each value is one of "error", "warn" or "ignore".

This option takes precedence over anything in `problems.matchers`.

Package names are taken from `lib.getName`, which looks at the `pname` first and falls back to extracting the "pname" part from the `name` attribute.

See [Installing packages with problems](https://nixos.org/manual/nixpkgs/stable/#sec-ignore-problems) in the NixOS manual.

*Type:* attribute set of attribute set of (one of "ignore", "warn", "error")

*Default:*

```nix
{ }
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `problems.matchers`

A more powerful and less ergonomic version of `problems.handlers`. Each value is a matcher, that may match onto certain properties of a problem and specify a handler for them.

If multiple matchers match a problem, the handler with the highest severity (error > warn > ignore) will be used. Values in `problems.handlers` always take precedence over matchers.

Any matchers must not contain both a `package` and `name` field, for this should be handled by using `problems.handlers` instead.

*Type:* list of (submodule)

*Default:*

```nix
[ ]
```

*Example:*

```nix
[
  {
    handler = "warn";
    kind = "maintainerless";
  }
  {
    handler = "error";
    package = "myPackageICareAbout";
  }
]
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `problems.matchers.*.package`

Match problems of packages with this name

*Type:* null or string

*Default:*

```nix
null
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `problems.matchers.*.handler`

Specify the handler for matched problems

*Type:* one of "ignore", "warn", "error"

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `problems.matchers.*.kind`

Match problems of this problem kind

*Type:* null or one of "broken", "deprecated", "maintainerless", "removal"

*Default:*

```nix
null
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `problems.matchers.*.name`

Match problems with this problem name

*Type:* null or string

*Default:*

```nix
null
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `recursionMode`

In which way to recurse through Nixpkgs. In most cases you want keep this as the default. You can use this to emulate how `hydra` and `search` are going through Nixpkgs.

*Type:* one of "hydra", "eval", "search"

*Default:*

```nix
"eval"
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `replaceBootstrapFiles`

Use the bootstrap files returned instead of the default bootstrap files. The default bootstrap files are passed as an argument. Changing the default may cause a mass rebuild.

*Type:* function that evaluates to a(n) attribute set of package

*Default:*

```nix
lib.id
```

*Example:*

```nix
prevFiles:
let
  replacements = {
    "sha256-YQlr088HPoVWBU2jpPhpIMyOyoEDZYDw1y60SGGbUM0=" = import <nix/fetchurl.nix> {
      url = "(custom glibc linux x86_64 bootstrap-tools.tar.xz)";
      hash = "(...)";
    };
    "sha256-QrTEnQTBM1Y/qV9odq8irZkQSD9uOMbs2Q5NgCvKCNQ=" = import <nix/fetchurl.nix> {
      url = "(custom glibc linux x86_64 busybox)";
      hash = "(...)";
      executable = true;
    };
  };
in
builtins.mapAttrs (name: prev: replacements.${prev.outputHash} or prev) prevFiles
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `replaceStdenv`

A function to replace the standard environment (stdenv).

The function receives an attribute set with `pkgs` and should return a stdenv derivation.

This can be used to globally replace the stdenv with a custom one, for example to use ccache or distcc. Changing the default may cause a mass rebuild.

*Type:* null or (function that evaluates to a(n) package)

*Default:*

```nix
null
```

*Example:*

```nix
{ pkgs }: pkgs.ccacheStdenv
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `rewriteURL`

A hook to rewrite/filter URLs before they are fetched.

The function is passed the URL as a string, and is expected to return a new URL, or null if the given URL should not be attempted.

This function is applied *prior* to resolving mirror:// URLs.

The intended use is to allow URL rewriting to insert company-internal mirrors, or work around company firewalls and similar network restrictions.

*Type:* null or (function that evaluates to a(n) (null or string))

*Default:*

```nix
null
```

*Example:*

```nix
{
  # Use Nix like it's 2024! ;-)
  rewriteURL = url: "https://web.archive.org/web/2024/${url}";
}
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `rocmSupport`

Whether to build packages with ROCm support by default while building nixpkgs packages. Changing the default may cause a mass rebuild.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `showDerivationWarnings`

Which warnings to display for potentially dangerous or deprecated values passed into `stdenv.mkDerivation`.

A list of warnings can be found in [/pkgs/stdenv/generic/check-meta.nix](https://github.com/NixOS/nixpkgs/blob/master/pkgs/stdenv/generic/check-meta.nix).

This is not a stable interface; warnings may be added, changed or removed without prior notice.

*Type:* list of value "maintainerless" (singular enum)

*Default:*

```nix
[ ]
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `strictDepsByDefault`

Whether to set `strictDeps` to true by default while building nixpkgs packages. Changing the default may cause a mass rebuild.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `structuredAttrsByDefault`

Whether to set `__structuredAttrs` to true by default while building nixpkgs packages. Changing the default may cause a mass rebuild.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

### `warnUndeclaredOptions`

Whether to warn when `config` contains an unrecognized attribute.

*Type:* boolean

*Default:*

```nix
false
```

*Declared by:*

- [`pkgs/top-level/config.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/pkgs/top-level/config.nix)

## Declarative Package Management

### Build an environment

Using `packageOverrides`, it is possible to manage packages declaratively. This means that we can list all of our desired packages within a declarative Nix expression. For example, to have `aspell`, `bc`, `ffmpeg`, `coreutils`, `gdb`, `nix`, `emscripten`, `jq`, `nox`, and `silver-searcher`, we could use the following in `~/.config/nixpkgs/config.nix`:

```nix
{
  packageOverrides =
    pkgs: with pkgs; {
      myPackages = pkgs.buildEnv {
        name = "my-packages";
        paths = [
          aspell
          bc
          coreutils
          gdb
          ffmpeg
          nix
          emscripten
          jq
          nox
          silver-searcher
        ];
      };
    };
}
```

To install it into our environment, you can just run `nix-env -iA nixpkgs.myPackages`. If you want to load the packages to be built from a working copy of `nixpkgs` you just run `nix-env -f. -iA myPackages`. To explore what's been installed, just look through `~/.nix-profile/`. You can see that a lot of stuff has been installed. Some of this stuff is useful some of it isn't. Let's tell Nixpkgs to only link the stuff that we want:

```nix
{
  packageOverrides =
    pkgs: with pkgs; {
      myPackages = pkgs.buildEnv {
        name = "my-packages";
        paths = [
          aspell
          bc
          coreutils
          gdb
          ffmpeg
          nix
          emscripten
          jq
          nox
          silver-searcher
        ];
        pathsToLink = [
          "/share"
          "/bin"
        ];
      };
    };
}
```

`pathsToLink` tells Nixpkgs to only link the paths listed which gets rid of the extra stuff in the profile. `/bin` and `/share` are good defaults for a user environment, getting rid of the clutter. If you are running on Nix on macOS, you may want to add another path as well, `/Applications`, that makes GUI apps available.

### Getting documentation

After building that new environment, look through `~/.nix-profile` to make sure everything is there that we wanted. Discerning readers will note that some files are missing. Look inside `~/.nix-profile/share/man/man1/` to verify this. There are no man pages for any of the Nix tools! This is because some packages like Nix have multiple outputs for things like documentation (see section 4). Let's make Nix install those as well.

```nix
{
  packageOverrides =
    pkgs: with pkgs; {
      myPackages = pkgs.buildEnv {
        name = "my-packages";
        paths = [
          aspell
          bc
          coreutils
          ffmpeg
          nix
          emscripten
          jq
          nox
          silver-searcher
        ];
        pathsToLink = [
          "/share/man"
          "/share/doc"
          "/bin"
        ];
        extraOutputsToInstall = [
          "man"
          "doc"
        ];
      };
    };
}
```

This provides us with some useful documentation for using our packages. However, if we actually want those manpages to be detected by man, we need to set up our environment. This can also be managed within Nix expressions.

```nix
{
  packageOverrides = pkgs: {
    myProfile = pkgs.writeText "my-profile" ''
      export PATH=$HOME/.nix-profile/bin:/nix/var/nix/profiles/default/bin:/sbin:/bin:/usr/sbin:/usr/bin
      export MANPATH=$HOME/.nix-profile/share/man:/nix/var/nix/profiles/default/share/man:/usr/share/man
    '';
    myPackages = pkgs.buildEnv {
      name = "my-packages";
      paths = with pkgs; [
        (runCommand "profile" { } ''
          mkdir -p $out/etc/profile.d
          cp ${myProfile} $out/etc/profile.d/my-profile.sh
        '')
        aspell
        bc
        coreutils
        ffmpeg
        man
        nix
        emscripten
        jq
        nox
        silver-searcher
      ];
      pathsToLink = [
        "/share/man"
        "/share/doc"
        "/bin"
        "/etc"
      ];
      extraOutputsToInstall = [
        "man"
        "doc"
      ];
    };
  };
}
```

For this to work fully, you must also have this script sourced when you are logged in. Try adding something like this to your `~/.profile` file:

```ShellSession
#!/bin/sh
if [ -d "${HOME}/.nix-profile/etc/profile.d" ]; then
  for i in "${HOME}/.nix-profile/etc/profile.d/"*.sh; do
    if [ -r "$i" ]; then
      . "$i"
    fi
  done
fi
```

Now just run `. "${HOME}/.profile"` and you can start loading man pages from your environment.

### GNU info setup

Configuring GNU info is a little bit trickier than man pages. To work correctly, info needs a database to be generated. This can be done with some small modifications to our environment scripts.

```nix
{
  packageOverrides = pkgs: {
    myProfile = pkgs.writeText "my-profile" ''
      export PATH=$HOME/.nix-profile/bin:/nix/var/nix/profiles/default/bin:/sbin:/bin:/usr/sbin:/usr/bin
      export MANPATH=$HOME/.nix-profile/share/man:/nix/var/nix/profiles/default/share/man:/usr/share/man
      export INFOPATH=$HOME/.nix-profile/share/info:/nix/var/nix/profiles/default/share/info:/usr/share/info
    '';
    myPackages = pkgs.buildEnv {
      name = "my-packages";
      paths = with pkgs; [
        (runCommand "profile" { } ''
          mkdir -p $out/etc/profile.d
          cp ${myProfile} $out/etc/profile.d/my-profile.sh
        '')
        aspell
        bc
        coreutils
        ffmpeg
        man
        nix
        emscripten
        jq
        nox
        silver-searcher
        texinfoInteractive
      ];
      pathsToLink = [
        "/share/man"
        "/share/doc"
        "/share/info"
        "/bin"
        "/etc"
      ];
      extraOutputsToInstall = [
        "man"
        "doc"
        "info"
      ];
      postBuild = ''
        if [ -x $out/bin/install-info -a -w $out/share/info ]; then
          shopt -s nullglob
          for i in $out/share/info/*.info $out/share/info/*.info.gz; do
              $out/bin/install-info $i $out/share/info/dir
          done
        fi
      '';
    };
  };
}
```

`postBuild` tells Nixpkgs to run a command after building the environment. In this case, `install-info` adds the installed info pages to `dir` which is GNU info's default root node. Note that `texinfoInteractive` is added to the environment to give the `install-info` command.
