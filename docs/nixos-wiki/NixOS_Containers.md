---
title: "NixOS Containers"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_Containers"
license: "MIT"
updated: "2026-05-30"
revision: 32124
categories: ["Server", "NixOS", "Container"]
aliases: ["Containers"]
---

# NixOS Containers

Setup native [systemd-nspawn](https://wiki.archlinux.org/title/systemd-nspawn) containers, which are running NixOS and are configured and managed by NixOS using the `containers` directive.

See [Docker](Docker.md) page for OCI container (Docker, Podman) configuration.

### Configuration

The following example creates a container called webserver running a httpd web server. It will start automatically at boot and has its private network subnet.

`/etc/nixos/configuration.nix`
```nix
networking.nat = {
  enable = true;
  # Use "ve-*" when using nftables instead of iptables
  internalInterfaces = ["ve-+"];
  externalInterface = "ens3";
  # Lazy IPv6 connectivity for the container
  enableIPv6 = true;
};

containers.webserver = {
  autoStart = true;
  privateNetwork = true;
  hostAddress = "192.168.100.10";
  localAddress = "192.168.100.11";
  hostAddress6 = "fc00::1";
  localAddress6 = "fc00::2";
  config = { config, pkgs, lib, ... }: {

    services.httpd = {
      enable = true;
      adminAddr = "admin@example.org";
    };

    networking = {
      firewall.allowedTCPPorts = [ 80 ];

      # Use systemd-resolved inside the container
      # Workaround for bug https://github.com/NixOS/nixpkgs/issues/162686
      useHostResolvConf = lib.mkForce false;
    };

    services.resolved.enable = true;

    system.stateVersion = "26.05";
  };
};
```

In order to reach the web application on the host system, we have to open [Firewall](Firewall.md) port 80 and also configure NAT through `networking.nat`. The web service of the container will be available at <http://192.168.100.11>

#### Networking

> **This article or section needs to be expanded.**

By default, if `privateNetwork` is not set, the container shares the network with the host, enabling it to bind any port on any interface. However, when `privateNetwork` is set to `true`, the container gains its private virtual `eth0` and `ve-<container_name>` on the host. This isolation is beneficial when you want the container to have its dedicated networking stack.

**NAT (Network Address Translation)**

In order to allow the container to connect to the internet, you have to configure NAT through `networking.nat`.

`/etc/nixos/configuration.nix`
```nix
networking.nat = {
  enable = true;
  # Use "ve-*" when using nftables instead of iptables
  internalInterfaces = ["ve-+"];
  externalInterface = "ens3";
  # Lazy IPv6 connectivity for the container
  enableIPv6 = true;
};
```

**Bridge**

Connect a container to a bridge using Network Manager interfaces:

`/etc/nixos/configuration.nix`
```nix
networking = {
  bridges.br0.interfaces = [ "eth0s31f6" ]; # Adjust interface accordingly

  # Get bridge-ip with DHCP
  useDHCP = false;
  interfaces."br0".useDHCP = true;

  # Set bridge-ip static
  interfaces."br0".ipv4.addresses = [{
    address = "192.168.100.3";
    prefixLength = 24;
  }];
  defaultGateway = "192.168.100.1";
  nameservers = [ "192.168.100.1" ];
};

containers.<name> = {
  privateNetwork = true;
  hostBridge = "br0"; # Specify the bridge name
  localAddress = "192.168.100.5/24";
  config = { };
};
```

**Without privateNetwork (simpler)**

If the service can be accessed by changing its port, the private network is not needed necessarily. Be careful to not use occupied ports. This example runs an Actual server on port 3003. It can be accessed through the host at `http://localhost:3003`. Since `privateNetwork` is not defined, it defaults to `false`.

`/etc/nixos/configuration.nix`
```nix
containers.actualContainer = {
  autoStart = true;
  config = {...}: {
    services.actual = {
      enable = true;
      settings.port = 3003;
    };
  };
};
```

### Usage

List containers

```console
# machinectl list
```

Checking the status of the container

```console
# systemctl status container@webserver
```

Login into the container

```console
# nixos-container root-login webserver
```

Start or stop a container

```console
# nixos-container start webserver
# nixos-container stop webserver
```

Destroy a container including its file system

```console
# nixos-container destroy webserver
```

View log for container

```console
# journalctl -M webserver
```

Further informations are available in the [NixOS Manual, NixOS manual](https://nixos.org/nixos/manual/#ch-containers).

## Tips and tricks

### Define and create nixos-container from a Flake file

We can define and create a custom container called `container` from a file stored as `flake.nix`. In this case we use the unstable branch of the nixpkgs repository as a source.

`/etc/nixos/configuration.nix`
```nix
{
  inputs.nixpkgs.url = "nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }: {

    nixosConfigurations.container = nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      modules =
        [ ({ pkgs, ... }: {
            boot.isContainer = true;

            networking.firewall.allowedTCPPorts = [ 80 ];

            services.httpd = {
              enable = true;
              adminAddr = "morty@example.org";
            };
          })
        ];
    };

  };
}
```

To create and run that container, enter following commands. In this example the `flake.nix` file is in the same directory.

```console
# nixos-container create flake-test --flake .
host IP is 10.233.4.1, container IP is 10.233.4.2

# nixos-container start flake-test
```

### Use agenix secrets in container

To add `agenix` secrets to a container bind mount the `ssh-host.key` and import the `agenix.nixosModule` and set `age.identityPaths` [Source](https://discourse.nixos.org/t/secrets-inside-nixos-containers/34403/6)

`/etc/nixos/configuration.nix`
```nix
{ agenix, ... }:
{

  containers."withSecret" = {

    # pass the private key to the container for agenix to decrypt the secret
    bindMounts."/etc/ssh/ssh_host_ed25519_key".isReadOnly = true;

    config =
      {
        config,
        lib,
        pkgs,
        ...
      }:
      {
        imports = [ agenix.nixosModules.default ]; # import agenix-module into the nixos-container

        age.identityPaths = [ "/etc/ssh/ssh_host_ed25519_key" ]; # isn't set automatically when openssh is not setup
        # import the secret
        age.secrets."secret-name" = {
          file = ../secrets/secret.age;
        };
      };
  };
}
```

### Bridge together two nixos-containers

**Target:**

Create two containers, both with `privateNetwork = true;`:

- `containerA` at 192.168.100.2
  - which will access `containerB`
- `containerB` at 192.168.100.3
  - which runs an httpd server at <http://localhost:80>

They should be connected with a bridge `br0` and both should have internet address.

Assuming Network Manager is used, so the introduction of `systemd.network` should not interfere with the rest of the setup.

**Configuration:**

Create and configure the internet connection and the bridge:

`/etc/nixos/configuration.nix`
```nix
# Give containers access to the internet
networking.nat = {
  enable = true;
  internalInterfaces = [ "br0" ]; # Connect the bridge to the internet
  externalInterface = "wlp5s0";   # Adjust according to your internet interface
  # Lazy IPv6 connectivity for the container
  enableIPv6 = true;
};

# Both systemd-networkd and NetworkManager can exist in parallel on the same machine,
# when they manage a distinct set of interfaces.
# If upstream connectivity is managed by NetworkManager (for example, NM handles wifi and networkd does VM networking),
# set systemd.network.wait-online.enable to false so that boot isn't blocked on connectivity that networkd will never provide.
# https://wiki.nixos.org/wiki/Systemd/networkd#When_to_use
systemd.network = {
  enable = true;
  wait-online.enable = false;
  netdevs = {
      # Create the bridge interface
      # Each interface is stored as a seperate file under /etc/systemd/network by default
      # <number>-name is required so that it is not overwritten by other configurations of the same name
      # It is recommended that each filename is prefixed with a number smaller than "70" (e.g. 10-eth0.network).
      # https://www.freedesktop.org/software/systemd/man/latest/systemd.netdev.html
      "20-br0" = {
        netdevConfig = {
          Kind = "bridge";
          Name = "br0";
          # Sets a pre-determined mac address
          # Leave empty if you want the system to auto-assign a mac address to the bridge
          # MACAddress = "10:00:00:00:00:01";
        };
      };
  };
  networks = {
    # Configure the bridge for its desired function
    "40-br0" = {
      matchConfig.Name = "br0";
      # The address of the bridge
      # /29 is the netmask, it creates 2^(32-29) = 8 subnets
      # 2 are reserved (first and last), as Network Address and Broadcast Address
      # The bridge already takes up one subnet, so 3 addresses are already reserved
      # To bridge 2 networks, you need a netmask of <=29 for IPv4
      # https://www.calculator.net/ip-subnet-calculator.html?cclass=any&csubnet=29&cip=192.168.100.1&ctype=ipv4&x=Calculate
      # 192.168.100.0 - 192.168.100.7
      # Network Address   Usable Host Range              Broadcast Address
      # 192.168.100.0     192.168.100.1 - 192.168.100.6  192.168.100.7
      address = [
        "192.168.100.1/29"
      ];
      # bridgeConfig = {};
      # Disable address autoconfig when no IP configuration is required
      # networkConfig.LinkLocalAddressing = "no";
      # linkConfig = {
        # or "routable" with IP addresses configured
        # RequiredForOnline = "carrier";
      # };
    };
  };
};
```

Create and configure `containerA`:

`/etc/nixos/configuration.nix`
```nix
containers.containerA = {
  autoStart = true;
  privateNetwork = true;
  hostBridge = "br0";
  # hostAddress = "192.168.100.1";   # Not used when using hostBridge
  localAddress = "192.168.100.2/29"; # Should have the netmask if hostBridge is used
  config =
    { config, pkgs, lib, ... }:
    {
      system.stateVersion = "26.05";

      networking = {
        # Changes the gateway to the Network Address of the bridge, so that it has access to the internet
        # The bridge has access to the internet
        defaultGateway = {
          address = "192.168.100.1";
        };
      };

      networking = {
        # Use systemd-resolved inside the container
        # Workaround for bug https://github.com/NixOS/nixpkgs/issues/162686
        useHostResolvConf = lib.mkForce false;
      };

      services.resolved.enable = true;
    };
};
```

Create and configure `containerB`:

`/etc/nixos/configuration.nix`
```nix
containers.containerB = {
  autoStart = true;
  privateNetwork = true;
  hostBridge = "br0";
  # hostAddress = "192.168.100.1";   # Not used when using hostBridge
  localAddress = "192.168.100.3/29"; # Should have the netmask if hostBridge is used
  config =
    { config, pkgs, lib, ... }:
    {
      # test http server that uses port :80
      services.httpd = {
        enable = true;
      };

      system.stateVersion = "26.05";

      networking = {
        # Changes the gateway to the Network Address of the bridge, so that it has access to the internet
        # The bridge has access to the internet
        defaultGateway = {
          address = "192.168.100.1";
        };
      };

      networking = {
        firewall.allowedTCPPorts = [ 80 ];
        # Use systemd-resolved inside the container
        # Workaround for bug https://github.com/NixOS/nixpkgs/issues/162686
        useHostResolvConf = lib.mkForce false;
      };

      services.resolved.enable = true;
    };
};
```

You can test the connection between `containerA` and `containerB` by loggining into `containerA` and pinging `containerB`, curling to `containerB`'s httpd server or pinging an internet website:

```console
# nixos-container root-login containerA
[root@containerA:~]# ping 192.168.100.3 -c3       # Ping containerB
[root@containerA:~]# curl http://192.168.100.3:80 # Curl to containerB's httpd server
[root@containerA:~]# ping nixos.org -c3           # Ping an internet website
```

You can test the connection between the host machine and `containerA` or `containerB` by pinging `containerA`,  pinging `containerB` and curling to `containerB`'s httpd server:

```console
$ ping 192.168.100.2 -c3       # Ping containerA
$ ping 192.168.100.3 -c3       # Ping containerB
$ curl http://192.168.100.3:80 # Curl to containerB's httpd server
```

Note that with the command `ip address`, even if the interfaces of the containers are displayed (`vb-containerA` and `vb-containerB`), they only have a MAC address assigned, they do not have a separate ip address displayed. For extra configuring, maybe use the option `containers.<name>.extraVeths`.

Made with help of the `systemd.network` wiki page[^1] and this discourse post[^2].

## Troubleshooting

### I have changed the host's channel and some services are no longer functional

**Symptoms:**

- Lost data in PostgreSQL database
- MySQL has changed its path, where it creates the database

**Solution**

If you did not have a [`system.stateVersion`](https://search.nixos.org/options?show=system.stateVersion) option set inside your declarative container configuration, it will use the default one for the channel. Your data might be safe, if you did nothing meanwhile. Add the missing [`system.stateVersion`](https://search.nixos.org/options?show=system.stateVersion) to your container, rebuild, and possibly stop/start the container.

## See also

- [NixOS Manual, Chapter on Container Management](https://nixos.org/nixos/manual/#ch-containers)
- [Blog Article - Declarative NixOS Containers](https://blog.beardhatcode.be/2020/12/Declarative-Nixos-Containers.html)
- [NixOS Discourse - Extra-container: Run declarative containers without full system rebuilds](https://discourse.nixos.org/t/extra-container-run-declarative-containers-without-full-system-rebuilds/511)
- [Nixpkgs - nixos-container.pl](https://github.com/NixOS/nixpkgs/blob/master/pkgs/by-name/ni/nixos-container/nixos-container.pl)
- [Nixpkgs - nixos-containers.nix](https://github.com/NixOS/nixpkgs/blob/master/nixos/modules/virtualisation/nixos-containers.nix)
- [nixos-nspawn](https://nixcademy.com/2023/08/29/nixos-nspawn/)
- [tfc/nspawn-nixos](https://github.com/tfc/nspawn-nixos)
- MicroVMs as a more isolated alternative, e.g. with <https://github.com/astro/microvm.nix>

[^1]: [Systemd/networkd](Systemd/networkd.md)
[^2]: <https://discourse.nixos.org/t/how-to-connect-two-or-more-nixos-containers-together-their-internet-ports/77674/9?u=blastboomstrice>
