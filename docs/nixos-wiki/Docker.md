---
title: "Docker"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Docker"
license: "MIT"
updated: "2026-07-19"
revision: 33854
categories: ["Applications", "Virtualization", "Cookbook", "Software", "Server", "Container"]
aliases: ["Oci container"]
---

# Docker

[Docker](https://www.docker.com/) is a platform for building, packaging, and distributing applications inside containers. Containers bundle an application's code, configurations, and dependencies into a single object that runs consistently across different computing environments. Docker works well with NixOS through the virtualization module.[^1]

## Installation

#### Shell

To temporarily use Docker in a shell environment, you can run:

```console
$ nix-shell -p docker
```

This will provide a shell with Docker CLI available, but note that the Docker daemon will not be running. For full functionality, you'll need a system-level installation.

#### System setup

To install Docker on NixOS, add the virtualization.docker module to your system configuration at `/etc/nixos/configuration.nix`:[^2] (Note that it may take a restart for the group changes to take effect.)

```nix
# In /etc/nixos/configuration.nix
virtualisation.docker = {
  enable = true;
};

# Optional: Add your user to the "docker" group to run docker without sudo
users.users.<username>.extraGroups = [ "docker" ];
```

> **Security information:** Beware that the docker group membership is effectively [equivalent to being root](https://github.com/moby/moby/issues/9976)!\
> Consider using [rootless mode](Docker.md#rootless-docker).

> **Tip:** In order to affect your NixOS system by your nix-language-specific changes you must first **evaluate** it:
>
> ```shell
> $ nixos-rebuild switch --sudo
> ```

For a comprehensive list of configuration options, refer to the [`virtualisation.docker`](https://search.nixos.org/options?show=virtualisation.docker) module options.

## Configuration

#### Basic

The basic Docker configuration on NixOS includes several options you can set in your `configuration.nix` file:

```nix
virtualisation.docker = {
  enable = true;
  # Set up resource limits
  daemon.settings = {
    experimental = true;
    default-address-pools = [
      {
        base = "172.30.0.0/16";
        size = 24;
      }
    ];
  };
};
```

#### Advanced

For more advanced configuration, you can customize Docker daemon options and networking:

```nix
virtualisation.docker = {
  enable = true;
  # Customize Docker daemon settings using the daemon.settings option
  daemon.settings = {
    dns = [ "1.1.1.1" "8.8.8.8" ];
    log-driver = "journald";
    registry-mirrors = [ "https://mirror.gcr.io" ];
    storage-driver = "overlay2";
  };
  # Use the rootless mode - run Docker daemon as non-root user
  rootless = {
    enable = true;
    setSocketVariable = true;
  };
};
```

## Docker Compose

Currently, there are two options to use Docker Compose with NixOS: Arion or Compose2Nix.

With Arion, you can specify most Docker Compose options in Nix Syntax, and Arion will generate a `docker-compose.yml` file internally. The result is a systemd service that starts and stops the container.

Compose2Nix, generates all necessary configs directly from the `docker-compose.yml`, which is easier when using an already existing Docker Compose project. The result is similar to that from Arion: a systemd service is created that handles starting and stopping the container.

### Arion

[Arion](https://docs.hercules-ci.com/arion/) is created for running Nix-based projects in Docker Compose. It uses the NixOS module system for configuration, it can bypass `docker build` and lets you use dockerTools or use the store directly in the containers. The images/containers can be typical dockerTools style images or full NixOS configs.

To use Arion, you first need to add its module to your NixOS configuration:

```nix
modules = [ arion.nixosModules.arion ];
```

After that, you can access its options under

```nix
virtualisation.arion = {}
```

A config for a simple container could look like this:

```nix
virtualisation.arion = {
  backend = "docker";
  projects = {
    "db".settings.services."db".service = {
      image = "";
      restart = "unless-stopped";
      environment = { POSTGRESS_PASSWORD = "password"; };
    };
  };
};
```

### Compose2Nix

With [compose2nix](https://github.com/aksiksi/compose2nix) you can generate [oci-containers](https://search.nixos.org/options?query=virtualisation.oci-containers) config from a `docker-compose.yaml`.

#### Install

To use `compose2nix` with `nix-shell` you can use

```console
$ nix shell github:aksiksi/compose2nix
$ compose2nix -h
```

To install `compose2nix` to NixOS, add the repo to your flake inputs

```nix
compose2nix = {
  url = "github:aksiksi/compose2nix";
  inputs.nixpkgs.follows = "nixpkgs";
};
```

and add the package to your configuration

```nix
environment.systemPackages = [
  inputs.compose2nix.packages.x86_64-linux.default
];
```

#### Usage

After you have installed `compose2nix`, you can run `compose2nix` in the directory with your `docker-compose.yml`, which will output a `docker-compose.nix`.

Alternatively, you can specify the input and output files with the following flags

```console
$ compose2nix -inputs input.yml -output output.nix -runtime docker
```

The `-runtime` flag specifies the runtime. Here, we select `docker`. Options are `podman` and `docker`. The default is `podman`

## Tips and tricks

### Docker on btrfs

If you use the [btrfs](Btrfs.md) file system, you might need to set the [`storageDriver`](https://search.nixos.org/options?show=virtualisation.docker.storageDriver) option:

```nix
virtualisation.docker.storageDriver = "btrfs";
```

### Rootless Docker

[Rootless Docker](https://docs.docker.com/engine/security/rootless/) lets you run the Docker daemon as a non-root user for improved security. To do so, enable [`virtualisation.docker.rootless`](https://search.nixos.org/options?show=virtualisation.docker.rootless). This activates the user-level systemd Docker service. Additionally, the option [`setSocketVariable`](https://search.nixos.org/options?show=virtualisation.docker.rootless.setSocketVariable) configures the `DOCKER_HOST` environment variable to point to the rootless Docker instance.

```nix
virtualisation.docker = {
  # Consider disabling the system wide Docker daemon
  enable = false;

  rootless = {
    enable = true;
    setSocketVariable = true;
    # Optionally customize rootless Docker daemon settings
    daemon.settings = {
      data-root = "~/.local/docker";
      dns = [ "1.1.1.1" "8.8.8.8" ];
      registry-mirrors = [ "https://mirror.gcr.io" ];
    };
  };
};
```

A system reboot is required for these changes to take effect. Alternatively, the environment variable can be set manually in the current shell session, and the user Docker service can be started with the following commands:

```console
$ export DOCKER_HOST=unix://$XDG_RUNTIME_DIR/docker.sock
$ systemctl --user start docker
```

> **Note:** User services do not persist after logging out by default. This will cause any Docker containers to stop if a user logs out. Set option [`users.users.<name>.linger`](https://search.nixos.org/options?show=users.users.*.linger) to true for Docker containers to persist. See [Systemd/User Services#Keeping user services running after logout](Systemd/User_Services.md) for more details.

To verify the status of the rootless Docker service:

```console
$ systemctl --user status docker
```

To confirm that Docker is running in rootless mode:

```console
$ docker info -f "{{println .SecurityOptions}}" | grep rootless
```

### Using Privileged Ports for Rootless Docker

Rootless containers are not able to bind ports from 0 to 1023 as such port can only be used by privileged users.  This problem can be solved by using port forwarding.

Assume you'd like a rootless container to make use of ports 53 (DNS; TPC and UDP) and 80 (web; TCP).  We may force the container to use port 8000 while the firewall is instructed for forward traffic from port 80 to 8000.  Same logic applies for port 53.  Refer to the following example:

```nixos
# Firewall
networking.firewall = {
  enable = true;
  allowedTCPPorts = [ 80 8000 53 5300 ];
  allowedUDPPorts = [ 53 5300 ];
  extraCommands = ''
    iptables -A PREROUTING -t nat -i eth0 -p TCP --dport 80 -j REDIRECT --to-port 8000
    iptables -A PREROUTING -t nat -i eth0 -p TCP --dport 53 -j REDIRECT --to-port 5300
    iptables -A PREROUTING -t nat -i eth0 -p UDP --dport 53 -j REDIRECT --to-port 5300
  '';
};

boot.kernel.sysctl = {
  "net.ipv4.conf.eth0.forwarding" = 1;    # enable port forwarding
};
```

Whilst the docker-compose.yaml might look like this:

```dockerfile
services:
  myserver:
    image: ...
    restart: always
    ports:
      - "5300:53/tcp"
      - "5300:53/udp"
      - "8000:80"
```

### Creating images with Nix

#### Building a docker image with nixpkgs

There is an entry for [dockerTools](https://nixos.org/nixpkgs/manual/#sec-pkgs-dockerTools) in the Nixpkgs manual for reference. In the linked page, they give the following example config:

```nix
buildImage {
  name = "redis";
  tag = "latest";

  fromImage = someBaseImage;
  fromImageName = null;
  fromImageTag = "latest";

  copyToRoot = pkgs.buildEnv {
    name = "image-root";
    paths = [ pkgs.redis ];
    pathsToLink = [ "/bin" ];
  };

  runAsRoot = ''
    #!${pkgs.runtimeShell}
    mkdir -p /data
  '';

  config = {
    Cmd = [ "/bin/redis-server" ];
    WorkingDir = "/data";
    Volumes = { "/data" = { }; };
  };

  diskSize = 1024;
  buildVMMemorySize = 512;
}
```

More examples can be found in the [nixpkgs](https://github.com/NixOS/nixpkgs/blob/master/pkgs/build-support/docker/examples.nix) repo.

Also check out the excellent article by [lethalman](https://lucabrunox.github.io/2016/04/cheap-docker-images-with-nix_15.html) about building minimal docker images with nix.

#### Reproducible image dates

The manual advises against using `created = "now"`, as that prevents images from being reproducible.

An alternative, if using [flakes](Flakes.md), is to do `created = "@" + builtins.toString self.lastModified`, which uses the commit date, and is therefore reproducible.

#### Calculating the sha256 for a pulled Docker image

The `sha256` argument of the `dockerTools.pullImage` function is the checksum of the archive generated by Skopeo. Since the archive contains the name and the tag of the image, Skopeo arguments used to fetch the image have to be identical to those used by the `dockerTools.pullImage` function.

For instance, the SHA of the following image

```nix
pkgs.dockerTools.pullImage{
  imageName = "lnl7/nix";
  finalImageTag = "2.0";
  imageDigest = "sha256:632268d5fd9ca87169c65353db99be8b4e2eb41833b626e09688f484222e860f";
  sha256 = "1x00ks05cz89k3wc460i03iyyjr7wlr28krk7znavfy2qx5a0hfd";
};
```

can be manually generated with the following shell commands

```console
$ skopeo copy docker://lnl7/nix@sha256:632268d5fd9ca87169c65353db99be8b4e2eb41833b626e09688f484222e860f docker-archive:///tmp/image.tgz:lnl7/nix:2.0
$ nix-hash --base32 --flat --type sha256 /tmp/image.tgz
1x00ks05cz89k3wc460i03iyyjr7wlr28krk7znavfy2qx5a0hfd
```

#### Directly Using Nix in Image Layers

Instead of copying Nix packages into Docker image layers, Docker can be configured to directly utilize the `nix-store` by integrating with [nix-snapshotter](https://github.com/pdtpartners/nix-snapshotter).

This will significantly reduce data duplication and the time it takes to pull images.

### Using Podman as an alternative

Podman is a daemonless container engine that can run Docker containers without elevated privileges. It can be used as a drop-in replacement for Docker in many cases:

```nix
# Enable Podman in configuration.nix
virtualisation.podman = {
  enable = true;
  # Create the default bridge network for podman
  defaultNetwork.settings.dns_enabled = true;
};

# Optionally, create a Docker compatibility alias
programs.zsh.shellAliases = {
  docker = "podman";
};
```

### Changing Docker Daemon's Data Root

By default, the Docker daemon stores images, containers, and build context on the root file system. To use a different storage location, specify a new `data-root` in your configuration:

```nix
virtualisation.docker.daemon.settings = {
  data-root = "/some-place/to-store-the-docker-data";
};
```

### Docker Containers as systemd Services

You can run Docker containers as systemd services using the `oci-containers` module:

```nix
virtualisation.oci-containers = {
  # backend defaults to "podman"
  backend = "docker";
  containers = {
    foo = {
      # ...
    };
  };
};
```

A more advanced example:

```nix
{ config, pkgs, ... }:

{
  config.virtualisation.oci-containers.containers = {
    hackagecompare = {
      image = "chrissound/hackagecomparestats-webserver:latest";
      ports = ["127.0.0.1:3010:3010"];
      volumes = [
        "/root/hackagecompare/packageStatistics.json:/root/hackagecompare/packageStatistics.json"
      ];
      cmd = [
        "--base-url"
        "\"/hackagecompare\""
      ];
    };
  };
}
```

See [oci-containers](https://search.nixos.org/options?from=0&size=50&sort=alpha_asc&query=virtualisation.oci-containers) for further options.

#### Usage

Unless otherwise specified, NixOS uses Podman to run OCI containers. Note that these are **user-specific**, so running commands with or without sudo can change your output.

List containers

```console
# podman ps
```

Update image

```console
# podman restart hackagecompare
```

List images

```console
# podman ls
```

Remove container

```console
# podman rm hackagecompare
```

Remove image

```console
# podman rmi c0d9a5f58afe
```

Update image

```console
# podman pull chrissound/hackagecomparestats-webserver:latest
```

Run interactive shell in running container

```console
# podman exec -ti $ContainerId /bin/sh
```

##### Exposing ports from the host

If you have a service running on the host that you want to connect to from the container, you could try connecting to the hostname `host.containers.internal` (or `host.docker.internal` for podman), but this might require additional networking setup

##### Exposing sockets from the host

If you have a service running on the host that exposes a socket, such as mariadb, you can also expose that socket to the container instead. You'll want to expose the folder the socket is in as a volume - so:

```nix
volumes = [
  "/var/run/mysqld:/mysqld"
];
```

to provide access to `/var/run/mysqld/mysqld.sock`. Sadly, this means you'll have to restart the container when /var/run/mysqld is replaced, e.g. on an upgrade.

### Running the docker daemon from nix-the-package-manager - not NixOS

This is not supported. You're better off installing the docker daemon ["the normal non-nix way"](https://docs.docker.com/engine/install/).

See the discourse discussion: [How to run docker daemon from nix (not NixOS)](https://discourse.nixos.org/t/how-to-run-docker-daemon-from-nix-not-nixos/43413) for more.

## Troubleshooting

### Cannot connect to the Docker daemon

If you encounter errors connecting to the Docker daemon, check that: - The Docker service is running: `systemctl status docker` - Your user is in the docker [group](User_management.md#adding-user-to-a-group): `groups | grep docker` - You've logged out and back in after adding your user to the docker group

### Storage space issues

When Docker uses too much disk space:

```nix
# Remove unused containers, networks, images, and volumes
docker system prune -a --volumes

# Configure Docker daemon to automatically prune in configuration.nix
virtualisation.docker.daemon.settings = {
  pruning = {
    enabled = true;
    interval = "24h";
  };
};
```

### Network conflicts

Docker's default subnet (\`172.17.0.0/16\`) might conflict with your existing network. Configure a different subnet in your `configuration.nix`:

```nix
virtualisation.docker.daemon.settings = {
  default-address-pools = [
    {
      base = "192.168.0.0/16";
      size = 24;
    }
  ];
};
```

### Cannot connect to public Wi-Fi, when using Docker

When connecting to a public Wi-Fi, where the login page's IP-Address is within the Docker network range, accessing the Internet might not be possible. This has been reported when trying to connect to the WIFIonICE of the Deutsche Bahn (DB). They use the `172.18.x.x` address range.

This can be resolved by changing the default address pool that Docker uses.

```nix
virtualisation.docker = {
  enable = true;
  daemon.settings = {
    "default-address-pools" = [
      { "base" = "172.27.0.0/16"; "size" = 24; }
    ];
  };
};
```

Restarting the container or Docker might be required.

### NVIDIA Docker Containers

If attempting to pass your nvidia gpu through to docker container(s), you will need to install `nvidia-container-toolkit` and enable cdi.

`configuration.nix`
```nix
{
  # virtualisation.docker.enable = true; # This option is deprecated, please set hardware.nvidia-container-toolkit.enable instead.

  hardware.nvidia-container-toolkit.enable = true;
  # Prevents: - Option enableNvidia on x86_64 requires 32-bit support libraries
  # Regular Docker
  virtualisation.docker.daemon.settings.features.cdi = true;
  # If using Rootless Docker
  # virtualisation.docker.rootless.daemon.settings.features.cdi = true;
}
```

You may also need to adjust your docker compose file to use cdi instead of the nvidia driver.

`compose.yml`
```yaml
services:
  ollama:
    image: ollama/ollama
    volumes:
      - ollama:/root/.ollama
    ports:
      - 11434:11434
    deploy:
      resources:
        reservations:
          devices:
            # Go from this:
            # - driver: nvidia
            #   count: all
            #   capabilities: [gpu]
            # To this:
            - driver: cdi
              capabilities: [gpu]
              device_ids:
                - nvidia.com/gpu=all
volumes:
  ollama: {}
```

## References

[^1]: <https://www.docker.com/resources/what-container/>
[^2]: <https://nixos.org/manual/nixos/stable/options#opt-virtualisation.docker.enable>

## See also

- [Run and Auto-Update Docker Containers on NixOS, Nixcademy](https://nixcademy.com/posts/auto-update-containers/)
