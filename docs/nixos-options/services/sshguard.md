---
title: "services.sshguard"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sshguard"
license: "MIT"
options: 8
---

# services.sshguard

## `services.sshguard.enable`

Whether to enable the sshguard service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/sshguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sshguard.nix)

## `services.sshguard.attack_threshold`

Block attackers when their cumulative attack score exceeds threshold. Most attacks have a score of 10.

**Type:** `signed integer`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/security/sshguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sshguard.nix)

## `services.sshguard.blacklist_file`

Blacklist an attacker when its score exceeds threshold. Blacklisted addresses are loaded from and added to blacklist-file.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/sshguard/blacklist.db"
```

**Declared in:** [nixos/modules/services/security/sshguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sshguard.nix)

## `services.sshguard.blacklist_threshold`

Blacklist an attacker when its score exceeds threshold. Blacklisted addresses are loaded from and added to blacklist-file.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
120
```

**Declared in:** [nixos/modules/services/security/sshguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sshguard.nix)

## `services.sshguard.blocktime`

Block attackers for initially blocktime seconds after exceeding threshold. Subsequent blocks increase by a factor of 1.5.

sshguard unblocks attacks at random intervals, so actual block times will be longer.

**Type:** `signed integer`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/security/sshguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sshguard.nix)

## `services.sshguard.detection_time`

Remember potential attackers for up to detection_time seconds before resetting their score.

**Type:** `signed integer`

**Default:**

```nix
1800
```

**Declared in:** [nixos/modules/services/security/sshguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sshguard.nix)

## `services.sshguard.services`

Systemd services sshguard should receive logs of.

**Type:** `list of string`

**Default:**

```nix
[
  "sshd"
]
```

**Example:**

```nix
[
  "sshd"
  "exim"
]
```

**Declared in:** [nixos/modules/services/security/sshguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sshguard.nix)

## `services.sshguard.whitelist`

Whitelist a list of addresses, hostnames, or address blocks.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "198.51.100.56"
  "198.51.100.2"
]
```

**Declared in:** [nixos/modules/services/security/sshguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/sshguard.nix)
