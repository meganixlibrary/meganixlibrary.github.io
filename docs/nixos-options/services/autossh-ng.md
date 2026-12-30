---
title: "services.autossh-ng"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.autossh-ng"
license: "MIT"
options: 6
---

# services.autossh-ng

## `services.autossh-ng.sessions`

Set of SSH sessions to start as systemd services. Each service is named 'autossh-ng-{session.name}'.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  socket-peer = {
    destination = "billremote@socks.host.net";
    extraArguments = "-L2222:localhost:22 -i \${config.age.secrets.privatekey.path}";
    user = "bill";
  };
}
```

**Declared in:** [nixos/modules/services/networking/autossh-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh-ng.nix)

## `services.autossh-ng.sessions.<name>.destination`

Destination to connect to

**Type:** `string`

**Example:**

```nix
"billremote@socks.host.net"
```

**Declared in:** [nixos/modules/services/networking/autossh-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh-ng.nix)

## `services.autossh-ng.sessions.<name>.extraArguments`

Arguments to be passed to the ssh process process. Some meaningful options include -D (open SOCKS proxy on local port), -R (forward remote port), -L (forward local port), -v (Enable debug), -i (identity file to use). Check ssh manual for the complete list.

**Type:** `strings concatenated with " "`

**Example:**

```nix
"-L2222:localhost:22 -i \${config.age.secrets.privatekey.path}"
```

**Declared in:** [nixos/modules/services/networking/autossh-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh-ng.nix)

## `services.autossh-ng.sessions.<name>.hostKeyChecking`

Whether to enable host key checking. The advantage of enabling host key checking is that it protects against AitM attacks, on the other hand disabling host key checking makes the autossh connection resilient against host key rotations of the destination machine.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/networking/autossh-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh-ng.nix)

## `services.autossh-ng.sessions.<name>.knownHostsFile`

If you enabled host key checking, use this file to verify destination host keys against.

**Type:** `absolute path`

**Example:**

```nix
"/home/bill/.ssh/known_hosts"
```

**Declared in:** [nixos/modules/services/networking/autossh-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh-ng.nix)

## `services.autossh-ng.sessions.<name>.user`

Name of the user the local session should run as

**Type:** `string`

**Example:**

```nix
"bill"
```

**Declared in:** [nixos/modules/services/networking/autossh-ng.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh-ng.nix)
