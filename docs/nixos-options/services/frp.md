---
title: "services.frp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.frp"
license: "MIT"
options: 7
---

# services.frp

## `services.frp.package`

The frp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.frp
```

**Declared in:** [nixos/modules/services/networking/frp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frp.nix)

## `services.frp.instances`

Frp instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/frp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frp.nix)

## `services.frp.instances.<name>.enable`

Whether to enable frp.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frp.nix)

## `services.frp.instances.<name>.environmentFiles`

List of paths files that follows systemd environmentfile structure. Can be used to pass secrets to settings attribute.

Example content of a file: SECRET_TOKEN=1234

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frp.nix)

## `services.frp.instances.<name>.extraConfig`

Extra frp TOML configuration included at the end of the generated configuration file. Especially useful for [port range mapping](https://github.com/fatedier/frp#port-range-mapping).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  {{- range $_, $v := parseNumberRangePair "6000-6006,6007" "6000-6006,6007" }}
  [[proxies]]
  name = "tcp-{{ $v.First }}"
  type = "tcp"
  localPort = {{ $v.First }}
  remotePort = {{ $v.Second }}
  {{- end }}
''
```

**Declared in:** [nixos/modules/services/networking/frp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frp.nix)

## `services.frp.instances.<name>.role`

The frp consists of `client` and `server`. The server is usually deployed on the machine with a public IP address, and the client is usually deployed on the machine where the Intranet service to be penetrated resides.

**Type:** `one of "server", "client"`

**Declared in:** [nixos/modules/services/networking/frp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frp.nix)

## `services.frp.instances.<name>.settings`

Frp configuration, for configuration options see the example of [client](https://github.com/fatedier/frp/blob/dev/conf/frpc_full_example.toml) or [server](https://github.com/fatedier/frp/blob/dev/conf/frps_full_example.toml) on github.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  proxies = [
    {
      localIP = "127.0.0.1";
      localPort = 22;
      name = "ssh";
      remotePort = 6000;
      type = "tcp";
    }
  ];
  serverAddr = "x.x.x.x";
  serverPort = 7000;
}
```

**Declared in:** [nixos/modules/services/networking/frp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frp.nix)
