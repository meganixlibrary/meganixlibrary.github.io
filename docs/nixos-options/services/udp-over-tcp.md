---
title: "services.udp-over-tcp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.udp-over-tcp"
license: "MIT"
options: 19
---

# services.udp-over-tcp

## `services.udp-over-tcp.package`

The udp-over-tcp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.udp-over-tcp
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp`

Mapping of TCP listening ports to UDP forwarding ports or configurations.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "0.0.0.0:443" = {
    forward = "127.0.0.1:51820";
    openFirewall = true;
  };
  "0.0.0.0:444" = {
    threads = 2;
    forward = "127.0.0.1:51821";
    bind = "127.0.0.1";
    recvBufferSize = 16384;
    sendBufferSize = 16384;
    recvTimeout = 10;
    fwmark = 1337;
    nodelay = true;
  };
}
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.bind`

Which local IP to bind the UDP socket to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.forward`

The IP and port to forward all traffic to.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.fwmark`

If given, sets the SO_MARK option on the TCP socket.

**Type:** `null or 32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.nodelay`

Enables TCP_NODELAY on the TCP socket.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.openFirewall`

Open the appropriate ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.recvBufferSize`

If given, sets the SO_RCVBUF option on the TCP socket to the given number of bytes. Changes the size of the operating system's receive buffer associated with the socket.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.recvTimeout`

An application timeout on receiving data from the TCP socket.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.sendBufferSize`

If given, sets the SO_SNDBUF option on the TCP socket to the given number of bytes. Changes the size of the operating system's send buffer associated with the socket.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.tcp2udp.<name>.threads`

Sets the number of worker threads to use. The default value is the number of cores available to the system.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.udp2tcp`

Mapping of UDP listening ports to TCP forwarding ports or configurations.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "0.0.0.0:51820" = {
    forward = "10.0.0.1:443";
    openFirewall = true;
  };
  "0.0.0.0:51821" = {
    forward = "10.0.0.1:444";
    recvBufferSize = 16384;
    sendBufferSize = 16384;
    recvTimeout = 10;
    fwmark = 1337;
    nodelay = true;
  };
}
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.udp2tcp.<name>.forward`

The IP and port to forward all traffic to.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.udp2tcp.<name>.fwmark`

If given, sets the SO_MARK option on the TCP socket.

**Type:** `null or 32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.udp2tcp.<name>.nodelay`

Enables TCP_NODELAY on the TCP socket.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.udp2tcp.<name>.openFirewall`

Open the appropriate ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.udp2tcp.<name>.recvBufferSize`

If given, sets the SO_RCVBUF option on the TCP socket to the given number of bytes. Changes the size of the operating system's receive buffer associated with the socket.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.udp2tcp.<name>.recvTimeout`

An application timeout on receiving data from the TCP socket.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)

## `services.udp-over-tcp.udp2tcp.<name>.sendBufferSize`

If given, sets the SO_SNDBUF option on the TCP socket to the given number of bytes. Changes the size of the operating system's send buffer associated with the socket.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/udp-over-tcp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/udp-over-tcp.nix)
