---
title: "services.proton-pass-agent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/proton-pass-agent.html"
license: "MIT"
options: 4
---

# services.proton-pass-agent

## `services.proton-pass-agent.enable`

Whether to enable Proton Pass as a SSH agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/proton-pass-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/proton-pass-agent.nix)

## `services.proton-pass-agent.package`

The proton-pass-cli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.proton-pass-cli
```

**Declared in:** [home-manager/modules/services/proton-pass-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/proton-pass-agent.nix)

## `services.proton-pass-agent.extraArgs`

Options given to `pass-cli ssh-agent shart` when the service is run.

See <https://protonpass.github.io/pass-cli/commands/ssh-agent/#passphrase-protected-ssh-keys> for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--share-id"
  "--vault-name"
  "MySshKeyVault"
  "--refresh-interval"
  "7200"
]
```

**Declared in:** [home-manager/modules/services/proton-pass-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/proton-pass-agent.nix)

## `services.proton-pass-agent.socket`

The agent's socket; interpreted as a suffix to `$XDG_RUNTIME_DIR` on Linux and `$(getconf DARWIN_USER_TEMP_DIR)` on macOS. This option adds the `--socket-path` argument to the command.

**Type:** `string`

**Default:**

```nix
"proton-pass-agent"
```

**Example:**

```nix
"proton-pass-agent/socket"
```

**Declared in:** [home-manager/modules/services/proton-pass-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/proton-pass-agent.nix)
