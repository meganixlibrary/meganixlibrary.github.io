---
title: "services.atlantis"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.atlantis"
license: "MIT"
options: 13
---

# services.atlantis

## `services.atlantis.enable`

Whether to enable Atlantis service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.package`

The atlantis package to use.

**Type:** `package`

**Default:**

```nix
pkgs.atlantis
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.credentials`

Secret files to pass to Atlantis and its Terraform subprocesses. Each attribute name is exported with the systemd credential path as its value. For example, a `TF_VAR_` attribute lets Terraform consume the file with `file(var.<name>)`. Values are loaded with systemd `LoadCredential`. Restart Atlantis to load changes to the files.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  TF_VAR_example_secret_file = "/run/secrets/example";
}
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.dataDir`

Data directory for Atlantis.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/atlantis"
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.environment`

Environment variables to pass to Atlantis and its Terraform subprocesses.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ATLANTIS_GH_USER = "atlantis-bot";
}
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.environmentFile`

Environment file containing secrets. Restart Atlantis to load changes to the file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/atlantis"
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.extraArgs`

Extra command-line arguments to pass to `atlantis server`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
]
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.extraPackages`

Extra packages to add to the Atlantis service PATH.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.opentofu pkgs.nix ]
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.group`

Group account under which Atlantis runs.

**Type:** `string`

**Default:**

```nix
"atlantis"
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.openFirewall`

Whether to open the firewall port for Atlantis.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.settings`

Settings written to the Atlantis server YAML configuration file. The generated file is stored in the Nix store and readable by other users. Keep secrets out of this option. Use [`services.atlantis.environmentFile`](#servicesatlantisenvironmentfile) to provide secret values as environment variables, or [`services.atlantis.credentials`](#servicesatlantiscredentials) to provide secret files whose paths are exposed as environment variables.

See the docs for details: <https://www.runatlantis.io/docs/server-configuration.html>

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  atlantis-url = "https://atlantis.example.com";
  gh-user = "github_user";
  repo-allowlist = "github.com/yourorg/yourrepo";
  default-tf-version = "1.12.2";
}
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.settings.port`

Port on which Atlantis listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4141
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)

## `services.atlantis.user`

User account under which Atlantis runs.

**Type:** `string`

**Default:**

```nix
"atlantis"
```

**Declared in:** [nixos/modules/services/web-apps/atlantis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/atlantis.nix)
