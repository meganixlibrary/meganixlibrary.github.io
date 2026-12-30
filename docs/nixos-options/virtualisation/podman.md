---
title: "virtualisation.podman"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.podman"
license: "MIT"
options: 21
---

# virtualisation.podman

## `virtualisation.podman.enable`

This option enables Podman, a daemonless container engine for developing, managing, and running OCI Containers on your Linux System.

It is a drop-in replacement for the `docker` command.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.enableNvidia`

**Deprecated**, please use [`hardware.nvidia-container-toolkit.enable`](../hardware/nvidia-container-toolkit.md#hardwarenvidia-container-toolkitenable) instead.

Enable use of Nvidia GPUs from within podman containers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.package`

The podman package to use. This package will automatically include extra packages and runtimes.

**Type:** `package`

**Default:**

```nix
pkgs.podman
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.autoPrune.enable`

Whether to periodically prune Podman resources. If enabled, a systemd timer will run `podman system prune -f` as specified by the `dates` option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.autoPrune.dates`

Specification (in the format described by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)) of the time at which the prune will occur.

**Type:** `string`

**Default:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.autoPrune.flags`

Any additional flags passed to `podman system prune`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--all"
]
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.defaultNetwork.settings`

Settings for podman's default network.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ dns_enabled = true; }
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.dns.interfaces`

List of network interfaces which should have DNS (port 53) traffic allowed. Auto-named interfaces (`podman0`, `podman1`, ...) are allowed by default. Add custom podman networks with an explicitly set interface name here.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.dns.openFirewall`

Whether to allow DNS (port 53) from all network interfaces configured in [`virtualisation.podman.dns.interfaces`](#virtualisationpodmandnsinterfaces) to aardvark-dns.

**Type:** `boolean`

**Default:**

```nix
config.networking.firewall.backend != "firewalld"
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.dockerCompat`

Create an alias mapping `docker` to `podman`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.dockerSocket.enable`

Make the Podman socket available in place of the Docker socket, so Docker tools can find the Podman socket.

Podman implements the Docker API.

Users must be in the `podman` group in order to connect. As with Docker, members of this group can gain root access.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.extraPackages`

Extra dependencies for podman to be placed on \$PATH in the wrapper.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.extraRuntimes`

Extra runtime packages to be installed in the Podman wrapper. Those are then placed in libexec/podman, i.e. are seen as podman internal commands.

**Type:** `list of package`

**Default:**

```nix
lib.optionals pkgs.stdenv.hostPlatform.isLinux [ pkgs.runc ]
```

**Example:**

```nix
[
  pkgs.gvisor
]
```

**Declared in:** [nixos/modules/virtualisation/podman/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/default.nix)

## `virtualisation.podman.networkSocket.enable`

Make the Podman and Docker compatibility API available over the network with TLS client certificate authentication.

This allows Docker clients to connect with the equivalents of the Docker CLI `-H` and `--tls*` family of options.

For certificate setup, see <https://docs.docker.com/engine/security/protect-access/>

This option is independent of [`virtualisation.podman.dockerSocket.enable`](#virtualisationpodmandockersocketenable).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/podman/network-socket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket.nix)

## `virtualisation.podman.networkSocket.listenAddress`

Interface address for receiving TLS connections.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/virtualisation/podman/network-socket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket.nix)

## `virtualisation.podman.networkSocket.openFirewall`

Whether to open the port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/podman/network-socket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket.nix)

## `virtualisation.podman.networkSocket.port`

TCP port number for receiving TLS connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2376
```

**Declared in:** [nixos/modules/virtualisation/podman/network-socket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket.nix)

## `virtualisation.podman.networkSocket.server`

Choice of TLS proxy server.

**Type:** `value "ghostunnel" (singular enum)`

**Example:**

```nix
"ghostunnel"
```

**Declared in:** [nixos/modules/virtualisation/podman/network-socket-ghostunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket-ghostunnel.nix), [nixos/modules/virtualisation/podman/network-socket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket.nix)

## `virtualisation.podman.networkSocket.tls.cacert`

Path to CA certificate to use for client authentication.

**Type:** `absolute path`

**Declared in:** [nixos/modules/virtualisation/podman/network-socket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket.nix)

## `virtualisation.podman.networkSocket.tls.cert`

Path to certificate describing the server.

**Type:** `absolute path`

**Declared in:** [nixos/modules/virtualisation/podman/network-socket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket.nix)

## `virtualisation.podman.networkSocket.tls.key`

Path to the private key corresponding to the server certificate.

Use a string for this setting. Otherwise it will be copied to the Nix store first, where it is readable by any system process.

**Type:** `absolute path`

**Declared in:** [nixos/modules/virtualisation/podman/network-socket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/podman/network-socket.nix)
