---
title: "services.libreqos"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.libreqos"
license: "MIT"
options: 4
---

# services.libreqos

## `services.libreqos.enable`

Whether to enable LibreQoS, a traffic shaping and quality-of-experience management platform.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/libreqos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreqos.nix)

## `services.libreqos.package`

The libreqos package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libreqos
```

**Declared in:** [nixos/modules/services/networking/libreqos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreqos.nix)

## `services.libreqos.openFirewall`

Whether to enable Whether to open the web UI port in the firewall. See `services.libreqos.settings.webserver_listen`. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/libreqos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreqos.nix)

## `services.libreqos.settings`

Rendered to `/etc/lqos.conf`.

See [example configuration](https://github.com/LibreQoE/LibreQoS/blob/main/src/lqos.example) for available options. Exactly one of the `bridge` or `single_interface` sections must be set.

The shaping data files `network.json` and `ShapedDevices.csv` in `/var/lib/libreqos` are mutable (optional) runtime data, normally managed through the web UI or a CRM integration. Empty files are created if they are missing. To manage them declaratively instead, symlink them into place:

```nix
systemd.tmpfiles.rules = [
  "L+ /var/lib/libreqos/network.json - - - - ${./network.json}"
  "L+ /var/lib/libreqos/ShapedDevices.csv - - - - ${./ShapedDevices.csv}"
];
```

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bridge = {
    use_xdp_bridge = false;
    to_internet = "eth0";
    to_network = "eth1";
  };
  queues = {
    uplink_bandwidth_mbps = 1000;
    downlink_bandwidth_mbps = 1000;
  };
}
```

**Declared in:** [nixos/modules/services/networking/libreqos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreqos.nix)
