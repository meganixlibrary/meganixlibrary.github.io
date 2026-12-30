---
title: "sshAuthSock"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/sshAuthSock.html"
license: "MIT"
options: 6
---

# sshAuthSock

## `sshAuthSock.enable`

Whether to set `SSH_AUTH_SOCK` in shells, systemd, and the D-BUS daemon unless it was already defined through SSH agent forwarding.

Typically, this module will be implicitly enabled and configured by SSH agent modules.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/ssh-auth-sock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/ssh-auth-sock.nix)

## `sshAuthSock.initialization.bash`

Code that initializes `SSH_AUTH_SOCK` in bash.

**Type:** `string`

**Example:**

```nix
"export SSH_AUTH_SOCK=$HOME/.ssh/agent.sock"
```

**Declared in:** [home-manager/modules/misc/ssh-auth-sock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/ssh-auth-sock.nix)

## `sshAuthSock.initialization.fish`

Code that initializes `SSH_AUTH_SOCK` in fish.

**Type:** `string`

**Example:**

```nix
"set -x SSH_AUTH_SOCK $HOME/.ssh/agent.sock"
```

**Declared in:** [home-manager/modules/misc/ssh-auth-sock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/ssh-auth-sock.nix)

## `sshAuthSock.initialization.nushell`

Code that initializes `SSH_AUTH_SOCK` in nushell.

**Type:** `string`

**Example:**

```nix
"$env.SSH_AUTH_SOCK = ($nu.home-dir | path join .ssh agent.sock)"
```

**Declared in:** [home-manager/modules/misc/ssh-auth-sock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/ssh-auth-sock.nix)

## `sshAuthSock.initialization.zsh`

Code that initializes `SSH_AUTH_SOCK` in zsh.

**Type:** `string`

**Default:**

```nix
config.sshAuthSock.initialization.bash
```

**Example:**

```nix
"export SSH_AUTH_SOCK=$HOME/.ssh/agent.sock"
```

**Declared in:** [home-manager/modules/misc/ssh-auth-sock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/ssh-auth-sock.nix)

## `sshAuthSock.systemd.socketProviderUnit`

The name of the systemd unit responsible for providing the `SSH_AUTH_SOCK`.

Services that rely on an active SSH authentication agent can reference this option to declare a dependency onto this unit, ensuring that the socket is available and being served before they start.

**Type:** `string`

**Example:**

```nix
"ssh-agent.service"
```

**Declared in:** [home-manager/modules/misc/ssh-auth-sock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/ssh-auth-sock.nix)
