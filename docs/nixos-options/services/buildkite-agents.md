---
title: "services.buildkite-agents"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.buildkite-agents"
license: "MIT"
options: 14
---

# services.buildkite-agents

## `services.buildkite-agents`

Attribute set of buildkite agents. The attribute key is combined with the hostname and a unique integer to create the final agent name. This can be overridden by setting the `name` attribute.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.enable`

Whether to enable this buildkite agent

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.package`

The buildkite-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.buildkite-agent
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.dataDir`

The workdir for the agent

**Type:** `string`

**Default:**

```nix
"/var/lib/buildkite-agent-‹name›"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.extraConfig`

Extra lines to be added verbatim to the configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"debug=true"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.extraGroups`

Groups the user for this buildkite agent should belong to

**Type:** `list of string`

**Default:**

```nix
[
  "keys"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.hooks`

"Agent" hooks to install. See <https://buildkite.com/docs/agent/v3/hooks> for possible options.

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  environment = ''
    export SECRET_VAR=`head -1 /run/keys/secret`
  '';
}
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.hooksPath`

Path to the directory storing the hooks. Consider using `services.buildkite-agents.<name>.hooks.<name>` instead.

**Type:** `absolute path`

**Default:**

generated from [`services.buildkite-agents.<name>.hooks`](#servicesbuildkite-agentsnamehooks)

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.name`

The name of the agent as seen in the buildkite dashboard.

**Type:** `string`

**Default:**

```nix
"%hostname-‹name›-%n"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.privateSshKeyPath`

OpenSSH private key

A run-time path to the key file, which is supposed to be provisioned outside of Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.runtimePackages`

Add programs to the buildkite-agent environment

**Type:** `list of package`

**Default:**

```nix
[ pkgs.bash pkgs.gnutar pkgs.gzip pkgs.git pkgs.nix ]
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.shell`

Command that buildkite-agent 3 will execute when it spawns a shell.

**Type:** `string`

**Default:**

```nix
"${pkgs.bash}/bin/bash -e -c"
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.tags`

Tags for the agent.

**Type:** `attribute set of (string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  docker = "true";
  queue = "default";
  ruby2 = "true";
}
```

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)

## `services.buildkite-agents.<name>.tokenPath`

The token from your Buildkite "Agents" page.

A run-time path to the token file, which is supposed to be provisioned outside of Nix store.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/continuous-integration/buildkite-agents.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/buildkite-agents.nix)
