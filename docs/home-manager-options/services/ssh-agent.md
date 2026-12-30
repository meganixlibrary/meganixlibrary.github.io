---
title: "services.ssh-agent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/ssh-agent.html"
license: "MIT"
options: 5
---

# services.ssh-agent

## `services.ssh-agent.enable`

Whether to enable OpenSSH private key agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/ssh-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-agent.nix)

## `services.ssh-agent.package`

The openssh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openssh
```

**Declared in:** [home-manager/modules/services/ssh-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-agent.nix)

## `services.ssh-agent.defaultMaximumIdentityLifetime`

Set a default value for the maximum lifetime in seconds of identities added to the agent.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Example:**

```nix
3600
```

**Declared in:** [home-manager/modules/services/ssh-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-agent.nix)

## `services.ssh-agent.pkcs11Whitelist`

Specify a list of approved path patterns for PKCS#11 and FIDO authenticator middleware libraries. When using the -s or -S options with `ssh-add(1)`, only libraries matching these patterns will be accepted.

See `ssh-agent(1)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "${pkgs.tpm2-pkcs11}/lib/*" ]
```

**Declared in:** [home-manager/modules/services/ssh-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-agent.nix)

## `services.ssh-agent.socket`

The agent's socket; interpreted as a suffix to `$XDG_RUNTIME_DIR` on Linux and `$(getconf DARWIN_USER_TEMP_DIR)` on macOS.

**Type:** `string`

**Default:**

```nix
"ssh-agent"
```

**Example:**

```nix
"ssh-agent/socket"
```

**Declared in:** [home-manager/modules/services/ssh-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/ssh-agent.nix)
