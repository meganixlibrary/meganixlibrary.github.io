---
title: "services.autossh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.autossh"
license: "MIT"
options: 5
---

# services.autossh

## `services.autossh.sessions`

List of AutoSSH sessions to start as systemd services. Each service is named 'autossh-{session.name}'.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    extraArguments = "-N -D4343 billremote@socks.host.net";
    monitoringPort = 20000;
    name = "socks-peer";
    user = "bill";
  }
]
```

**Declared in:** [nixos/modules/services/networking/autossh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh.nix)

## `services.autossh.sessions.*.extraArguments`

Arguments to be passed to AutoSSH and retransmitted to SSH process. Some meaningful options include -N (don't run remote command), -D (open SOCKS proxy on local port), -R (forward remote port), -L (forward local port), -v (Enable debug). Check ssh manual for the complete list.

**Type:** `strings concatenated with " "`

**Example:**

```nix
"-N -D4343 bill@socks.example.net"
```

**Declared in:** [nixos/modules/services/networking/autossh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh.nix)

## `services.autossh.sessions.*.monitoringPort`

Port to be used by AutoSSH for peer monitoring. Note, that AutoSSH also uses mport+1. Value of 0 disables the keep-alive style monitoring

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
0
```

**Example:**

```nix
20000
```

**Declared in:** [nixos/modules/services/networking/autossh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh.nix)

## `services.autossh.sessions.*.name`

Name of the local AutoSSH session

**Type:** `string`

**Example:**

```nix
"socks-peer"
```

**Declared in:** [nixos/modules/services/networking/autossh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh.nix)

## `services.autossh.sessions.*.user`

Name of the user the AutoSSH session should run as

**Type:** `string`

**Example:**

```nix
"bill"
```

**Declared in:** [nixos/modules/services/networking/autossh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/autossh.nix)
