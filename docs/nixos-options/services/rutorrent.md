---
title: "services.rutorrent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rutorrent"
license: "MIT"
options: 10
---

# services.rutorrent

## `services.rutorrent.enable`

Whether to enable ruTorrent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.dataDir`

Storage path of ruTorrent.

**Type:** `string`

**Default:**

```nix
"/var/lib/rutorrent"
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.group`

Group which runs the ruTorrent service.

**Type:** `string`

**Default:**

```nix
"rutorrent"
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.hostName`

FQDN for the ruTorrent instance.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.nginx.enable`

Whether to enable nginx virtual host management. Further nginx configuration can be done by adapting `services.nginx.virtualHosts.<name>`. See [`services.nginx.virtualHosts`](nginx/virtualHosts.md#servicesnginxvirtualhosts-1) for further information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.nginx.exposeInsecureRPC2mount`

If you do not enable one of the `rpc` or `httprpc` plugins you need to expose an RPC mount through scgi using this option. Warning: This allow to run arbitrary commands, as the rtorrent user, so make sure to use authentication. The simplest way would be to use the [`services.nginx.virtualHosts.<name>.basicAuth`](nginx/virtualHosts.md#servicesnginxvirtualhostsnamebasicauth) option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.plugins`

List of plugins to enable. See the list of [available plugins](https://github.com/Novik/ruTorrent/wiki/Plugins#currently-there-are-the-following-plugins). Note: the `unpack` plugin needs the nonfree `unrar` package. You need to either enable one of the `rpc` or `httprpc` plugin or enable the [`services.rutorrent.nginx.exposeInsecureRPC2mount`](#servicesrutorrentnginxexposeinsecurerpc2mount) option.

**Type:** `list of (string or package)`

**Default:**

```nix
[
  "httprpc"
]
```

**Example:**

```nix
[ "httprpc" "data" "diskspace" "edit" "erasedata" "theme" "trafic" ]
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.poolSettings`

Options for ruTorrent's PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  pm = "dynamic";
  "pm.max_children" = 32;
  "pm.max_requests" = 500;
  "pm.max_spare_servers" = 4;
  "pm.min_spare_servers" = 2;
  "pm.start_servers" = 2;
}
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.rpcSocket`

Path to rtorrent rpc socket.

**Type:** `string`

**Default:**

```nix
"config.services.rtorrent.rpcSocket"
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)

## `services.rutorrent.user`

User which runs the ruTorrent service.

**Type:** `string`

**Default:**

```nix
"rutorrent"
```

**Declared in:** [nixos/modules/services/web-apps/rutorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rutorrent.nix)
