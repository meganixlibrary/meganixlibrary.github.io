---
title: "lix"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=lix"
license: "MIT"
options: 11
---

# lix

## `lix.buildMachines`

Lix TOML configuration for remote builders

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines`

This option lists the machines to be used if distributed builds are enabled (see [`nix.distributedBuilds`](nix.md#nixdistributedbuilds)). Nix will perform derivations on those machines via SSH by copying the inputs to the Nix store on the remote machine, starting the build, then copying the output back to the local Nix store.

**Type:** `attribute set of (open submodule of (TOML value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.enable`

Whether to enable this machine statically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.jobs`

The maximum number of builds that Lix will execute in parallel on the machine. Typically, this should be equal to the number of CPU cores divided by the cores within the target machines configuration, i.e. `jobs * cores ~= cpu cores`

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.mandatory-features`

A list of *mandatory features*. A machine will only be used to build a derivation if all the machine’s mandatory features appear in the derivation’s `requiredSystemFeatures` attribute.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "big-parallel"
]
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.speed-factor`

The “speed factor”, indicating the relative speed of the machine. If there are multiple machines of the right type, Lix will prefer the fastest, taking load into account.

**Type:** `positive integer or floating point number, meaning >0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.ssh-key`

The path to the SSH private key with which to authenticate on the build machine. The private key must not have a passphrase. If null, the building user (root on NixOS machines) must have an appropriate ssh configuration to log in non-interactively.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/root/.ssh/id_buildhost_builduser"
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.ssh-public-host-key`

The public host key of this builder. If null, SSH will use its regular known-hosts file when connecting.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.supported-features`

A list of *supported features*. If a derivation has the `requiredSystemFeatures` attribute, then Lix will only schedule the derivation on a machine that has the specified features. For example, the attribute

```nix
requiredSystemFeatures = [ "kvm" ];
```

will cause the build to be performed on a machine that has the `kvm` feature.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "kvm"
  "big-parallel"
]
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.system-types`

A list of Nix platform type identifiers, such as `x86_64-darwin`. It is possible for a machine to support multiple platform types, e.g., `i686-linux` and `x86_64-linux`.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "x86_64-linux"
  "aarch64-linux"
]
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)

## `lix.buildMachines.machines.<name>.uri`

The URI of the remote store in the format `ssh[-ng]://[username@]hostname[?port=<port>]`, e.g. `ssh://nix@mac` or `ssh://mac`. If the ssh server is not listening on port 22 (e.g. port 1337 in this case) the URI would be `ssh[-ng]://nix@mac?port=1337`. The hostname may be an alias defined in your `~/.ssh/config`.

**Type:** `string`

**Example:**

```nix
"ssh-ng://andesite@andesite.lix.systems"
```

**Declared in:** [nixos/modules/config/lix-remote-build.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/lix-remote-build.nix)
