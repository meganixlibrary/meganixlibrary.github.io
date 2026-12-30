---
title: "services.libreswan"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.libreswan"
license: "MIT"
options: 5
---

# services.libreswan

## `services.libreswan.enable`

Whether to enable Libreswan IPsec service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/libreswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreswan.nix)

## `services.libreswan.configSetup`

Options to go in the 'config setup' section of the Libreswan IPsec configuration

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  protostack=netkey
  virtual_private=%v4:10.0.0.0/8,%v4:192.168.0.0/16,%v4:172.16.0.0/12,%v4:25.0.0.0/8,%v4:100.64.0.0/10,%v6:fd00::/8,%v6:fe80::/10
''
```

**Example:**

```nix
''
  secretsfile=/root/ipsec.secrets
  protostack=netkey
  virtual_private=%v4:10.0.0.0/8,%v4:192.168.0.0/16,%v4:172.16.0.0/12,%v4:25.0.0.0/8,%v4:100.64.0.0/10,%v6:fd00::/8,%v6:fe80::/10
''
```

**Declared in:** [nixos/modules/services/networking/libreswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreswan.nix)

## `services.libreswan.connections`

A set of connections to define for the Libreswan IPsec service

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ myconnection = ''
    auto=add
    left=%defaultroute
    leftid=@user

    right=my.vpn.com

    ikev2=no
    ikelifetime=8h
  '';
}
```

**Declared in:** [nixos/modules/services/networking/libreswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreswan.nix)

## `services.libreswan.disableRedirects`

Whether to disable send and accept redirects for all network interfaces. See the Libreswan [ FAQ](https://libreswan.org/wiki/FAQ#Why_is_it_recommended_to_disable_send_redirects_in_.2Fproc.2Fsys.2Fnet_.3F) page for why this is recommended.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/libreswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreswan.nix)

## `services.libreswan.policies`

A set of policies to apply to the IPsec connections.

> **Note:** The policy name must match the one of connection it needs to apply to.

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ private-or-clear = ''
    # Attempt opportunistic IPsec for the entire Internet
    0.0.0.0/0
    ::/0
  '';
}
```

**Declared in:** [nixos/modules/services/networking/libreswan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/libreswan.nix)
