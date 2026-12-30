---
title: "services.portmaster"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.portmaster"
license: "MIT"
options: 26
---

# services.portmaster

## `services.portmaster.enable`

Whether to enable Portmaster application firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.package`

The portmaster package to use.

**Type:** `package`

**Default:**

```nix
pkgs.portmaster
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.extraArgs`

Extra command-line arguments to pass to portmaster-core. Do not include secrets because these arguments are visible in the generated systemd unit and process list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--print-stack-on-exit"
]
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profilePrefix`

Prefix added to the display name of every declarative profile.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"[NixOS] "
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles`

Declarative per-application profiles keyed by logical name.

Profiles are imported through Portmaster's profile import API with `allowReplace`. Package-derived regular expressions remain stable across package updates. At least one entry in `packages` or `fingerprints` is required. Changing a profile's normalized fingerprints creates a different Portmaster identity and can leave the previous imported profile behind. Removing a declaration does not delete a previously imported profile.

The profiles are imported through the API address set with `core/listenAddress` in `settings`; an address set only in `settingsFile`, in `secretsFile` or with `--api-address` in `extraArgs` is not used for this.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Firefox = {
    packages = [
      {
        package = pkgs.firefox;
        directory = "lib/firefox";
      }
    ];
    settings.filter.defaultAction = "permit";
  };
}
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages`

Packages from which to derive Portmaster fingerprints.

A package can be specified directly for the default matching behavior, or as an attribute set to customize its generated fingerprint. Package-derived regular expressions do not include a specific store hash or package version and also match Nix-generated `.program-wrapped` executables by default.

**Type:** `list of ((submodule) or package convertible to it)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.curl
  {
    package = pkgs.go;
    directory = "share/go/bin";
  }
]
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages.*.package`

Package from which to derive a Portmaster fingerprint.

**Type:** `package`

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages.*.directory`

Relative directory below the package output that contains the executable. An empty string selects the output root.

**Type:** `string`

**Default:**

```nix
"bin"
```

**Example:**

```nix
"share/go/bin"
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages.*.name`

Executable name. Set this to `null` and disable `strictLast` to match every path below `directory`.

**Type:** `null or string`

**Default:**

```nix
package.meta.mainProgram or package.pname
```

**Example:**

```nix
"nmap"
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages.*.storeNameRegex`

Regular expression matching the package output name after the Nix store hash. `null` matches the package's `pname` with an optional version suffix.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"python3[0-9.]*-umu-launcher-unwrapped-[0-9.]+"
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages.*.strictHead`

Anchor the generated regular expression at the beginning.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages.*.strictLast`

Anchor the generated regular expression at the end.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages.*.type`

Fingerprint type used for the generated package regular expression.

**Type:** `one of "path", "cmdline"`

**Default:**

```nix
"path"
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.packages.*.wrapped`

Also match Nix wrapper names such as `.program-wrapped`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.fingerprints`

Additional Portmaster fingerprints for this profile. These are merged with fingerprints generated from `packages`.

Portmaster fingerprints are ORed, not ANDed, so broad fingerprints can match unrelated applications.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    key = "CHROME_DESKTOP";
    operation = "equals";
    type = "env";
    value = "vesktop.desktop";
  }
]
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.fingerprints.*.key`

Environment variable or metadata tag key. Required for `env` and `tag` fingerprints, and invalid for `path` and `cmdline` fingerprints.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.fingerprints.*.operation`

Operation used to compare the fingerprint value.

**Type:** `one of "equals", "prefix", "regex"`

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.fingerprints.*.type`

Portmaster fingerprint type.

**Type:** `one of "path", "cmdline", "env", "tag"`

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.fingerprints.*.value`

The value to match against.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.name`

Human-readable Portmaster profile name.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.profiles.<name>.settings`

Per-application Portmaster settings for this profile, using the upstream nested per-app configuration shape such as `history.enable`, `filter.defaultAction`, or `spn.use`. Global-only settings are rejected by Portmaster during sync.

Do not put secrets here; generated profile payloads are stored in the Nix store.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  filter = {
    defaultAction = "permit";
  };
}
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.secretsFile`

Sensitive global settings JSON file merged last into runtime `config.json`, keeping secret values out of the Nix store.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/portmaster-secrets.json"
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.settings`

Global Portmaster settings for runtime `config.json`. Per-application profiles are managed by `profiles`.

Inputs are merged per Portmaster setting key and later inputs win: this option, `settingsFile`, then `secretsFile`. Nested objects are flattened first, so `core.devMode` and `"core/devMode"` refer to the same setting.

When declarative configuration is active, the module owns runtime `config.json`; global changes made only through the UI are not preserved across service starts.

Do not put secrets here; values are stored in the Nix store. Use `secretsFile` instead.

Upstream currently documents the available keys in [basic_config.go](https://github.com/safing/portmaster/blob/v2.2.1/base/config/basic_config.go#L10-L96).

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "core/log/level" = "warning";
}
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.settings.devmode`

Enable development mode for debugging. It turns off authentication of the local API on 127.0.0.1:817, so every local process and user gets full control over Portmaster, and pages served from `localhost` can access the API. The packaged desktop client does not require this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.settingsFile`

Additional global settings JSON file merged after `settings`. Overlapping keys override values from that option.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/portmaster-settings.json"
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)

## `services.portmaster.stateDir`

Directory used for Portmaster's mutable state, configuration, and logs.

**Type:** `absolute path not in the Nix store`

**Default:**

```nix
"/var/lib/portmaster"
```

**Example:**

```nix
"/persist/portmaster"
```

**Declared in:** [nixos/modules/services/networking/portmaster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/portmaster.nix)
