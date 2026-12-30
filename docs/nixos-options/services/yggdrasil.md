---
title: "services.yggdrasil"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.yggdrasil"
license: "MIT"
options: 12
---

# services.yggdrasil

## `services.yggdrasil.enable`

Whether to enable the yggdrasil system service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.package`

The yggdrasil package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yggdrasil
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.denyDhcpcdInterfaces`

Disable the DHCP client for any interface whose name matches any of the shell glob patterns in this list. Use this option to prevent the DHCP client from broadcasting requests on the yggdrasil network. It is only necessary to do so when yggdrasil is running in TAP mode, because TUN interfaces do not support broadcasting.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tap*"
]
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.extraArgs`

Extra command line arguments.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-loglevel"
  "info"
]
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.group`

Group to grant access to the Yggdrasil control socket. If `null`, only root can access the socket.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"wheel"
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.openMulticastPort`

Whether to open the UDP port used for multicast peer discovery. The NixOS firewall blocks link-local communication, so in order to make incoming local peering work you will also need to configure `MulticastInterfaces` in your Yggdrasil configuration (`settings`). You will then have to add the ports that you configure there to your firewall configuration ([`networking.firewall.allowedTCPPorts`](../networking/firewall.md#networkingfirewallallowedtcpports) or [`networking.firewall.interfaces.<name>.allowedTCPPorts`](../networking/firewall.md#networkingfirewallinterfacesnameallowedtcpports)).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.persistentKeys`

Whether to enable automatic generation and persistence of keys. If enabled, a private key will be generated on first startup and stored at /var/lib/yggdrasil/private.pem. This ensures the Yggdrasil node retains the same IPv6 address across reboots.

If you have existing keys from a previous installation (in the old keys.json format at /var/lib/yggdrasil/keys.json), they will be automatically migrated to the new PEM format on first startup.

Note: This option is mutually exclusive with `settings.PrivateKeyPath`. If you want to use externally managed keys, use `settings.PrivateKeyPath` instead .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.settings`

Configuration for yggdrasil, as a structured Nix attribute set.

If you specify settings here, they will be used as persistent configuration and Yggdrasil will retain the same configuration (including IPv6 address if keys are provided) across restarts.

If no settings are specified, ephemeral keys are generated and the Yggdrasil interface will have a random IPv6 address each time the service is started.

Use `settings.PrivateKeyPath` to securely load private keys from files owned by root via systemd credentials.

The most important options have dedicated NixOS options above. You can also specify any other yggdrasil configuration option directly.

For a complete list of available options, see: https://yggdrasil-network.github.io/configurationref.html

You can use the command `nix-shell -p yggdrasil --run "yggdrasil -genconf"` to generate default configuration values with documentation.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  IfMTU = 65535;
  IfName = "ygg0";
  Listen = [
    "tcp://0.0.0.0:xxxxx"
  ];
  Peers = [
    "tcp://aa.bb.cc.dd:eeeee"
    "tcp://[aaaa:bbbb:cccc:dddd::eeee]:fffff"
  ];
  PrivateKeyPath = "/run/secrets/yggdrasil-key";
}
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.settings.AllowedPublicKeys`

List of peer public keys to allow incoming peering connections from. If left empty, all connections are allowed by default.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.settings.Listen`

Listen addresses for incoming connections. You need listeners to accept incoming peerings from non-local nodes.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tcp://0.0.0.0:xxxxx"
  "tls://[::]:yyyyy"
]
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.settings.Peers`

List of outbound peer connection strings. Connection strings can contain options, see the yggdrasil documentation.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tcp://aa.bb.cc.dd:eeeee"
  "tcp://[aaaa:bbbb:cccc:dddd::eeee]:fffff"
]
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)

## `services.yggdrasil.settings.PrivateKeyPath`

Path to the private key file on the host system. When specified, the key will be loaded via systemd credentials for secure access by the yggdrasil service.

Warning: Do not put private keys directly in the Nix store as they would be world-readable!

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/yggdrasil-private-key"
```

**Declared in:** [nixos/modules/services/networking/yggdrasil.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/yggdrasil.nix)
