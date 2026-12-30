---
title: "services.ssh-tpm-agent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/ssh-tpm-agent.html"
license: "MIT"
options: 4
---

# services.ssh-tpm-agent

## `services.ssh-tpm-agent.enable`

Whether to enable SSH agent for TPMs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/ssh-tpm-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-tpm-agent.nix)

## `services.ssh-tpm-agent.package`

The ssh-tpm-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ssh-tpm-agent
```

**Declared in:** [home-manager/modules/services/ssh-tpm-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-tpm-agent.nix)

## `services.ssh-tpm-agent.extraArgs`

Extra arguments to be passed to the ssh-tpm-agent executable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-cache"
  "-d"
]
```

**Declared in:** [home-manager/modules/services/ssh-tpm-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-tpm-agent.nix)

## `services.ssh-tpm-agent.keyDir`

Path of the directory to look for TPM sealed keys in, defaults to \$HOME/.ssh if unset

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/ssh-tpm-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-tpm-agent.nix)
