---
title: "virtualisation.oci-containers"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.oci-containers"
license: "MIT"
options: 34
---

# virtualisation.oci-containers

## `virtualisation.oci-containers.backend`

The underlying Docker implementation to use.

**Type:** `one of "podman", "docker"`

**Default:**

```nix
"podman"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers`

OCI (Docker) containers to run as systemd services.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.autoRemoveOnStop`

Automatically remove the container when it is stopped or killed

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.autoStart`

When enabled, the container is automatically started on boot. If this option is set to false, the container has to be started on-demand via its service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.capabilities`

Capabilities to configure for the container. When set to true, capability is added to the container. When set to false, capability is dropped from the container. When null, default runtime settings apply.

**Type:** `lazy attribute set of (null or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SYS_ADMIN = true;
  SYS_WRITE = false;
}
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.cmd`

Commandline arguments to pass to the image's entrypoint.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--port=9000"
]
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.dependsOn`

Define which other containers this one depends on. They will be added to both After and Requires for the unit.

Use the same name as the attribute under `virtualisation.oci-containers.containers`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
virtualisation.oci-containers.containers = {
  node1 = {};
  node2.dependsOn = [ "node1" ];
};
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.devices`

List of devices to attach to this container.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/dev/dri:/dev/dri"
]
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.entrypoint`

Override the default entrypoint of the image.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/bin/my-app"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.environment`

Environment variables to set for this container.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DATABASE_HOST = "db.example.com";
  DATABASE_PORT = "3306";
}
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.environmentFiles`

Environment files for this container.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/path/to/.env"
  "/path/to/.env.secret"
]
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.extraOptions`

Extra options for `podman run`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--network=host"
]
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.hostname`

The hostname of the container.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"hello-world"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.image`

OCI image to run.

**Type:** `string`

**Example:**

```nix
"library/hello-world"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.imageFile`

Path to an image file to load before running the image. This can be used to bypass pulling the image from the registry.

The `image` attribute must match the name and tag of the image contained in this file, as they will be used to run the container with that image. If they do not match, the image will be pulled from the registry as usual.

**Type:** `null or path in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.dockerTools.buildImage {...};
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.imageStream`

Path to a script that streams the desired image on standard output.

This option is mainly intended for use with `pkgs.dockerTools.streamLayeredImage` so that the intermediate image archive does not need to be stored in the Nix store. For larger images this optimization can significantly reduce Nix store churn compared to using the `imageFile` option, because you don't have to store a new copy of the image archive in the Nix store every time you change the image. Instead, if you stream the image then you only need to build and store the layers that differ from the previous image.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.dockerTools.streamLayeredImage {...};
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.labels`

Labels to attach to the container at runtime.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "traefik.https.routers.example.rule" = "Host(`example.container`)";
}
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.log-driver`

Logging driver for the container. The default of `"journald"` means that the container's logs will be handled as part of the systemd unit.

For more details and a full list of logging drivers, refer to respective backends documentation.

For Docker: [Docker engine documentation](https://docs.docker.com/engine/logging/configure/)

For Podman: Refer to the `docker-run(1)` man page.

**Type:** `string`

**Default:**

```nix
"journald"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.login.passwordFile`

Path to file containing password.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nixos/dockerhub-password.txt"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.login.registry`

Registry where to login to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://docker.pkg.github.com"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.login.username`

Username for login.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.networks`

Networks to attach the container to

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.podman`

Podman-specific settings in OCI containers. These must be null when using the `docker` backend.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.podman.sdnotify`

Determines how `podman` should notify systemd that the unit is ready. There are [three options](https://docs.podman.io/en/latest/markdown/podman-run.1.html#sdnotify-container-conmon-healthy-ignore):

- `conmon`: marks the unit as ready when the container has started.
- `healthy`: marks the unit as ready when the [container's healthcheck](https://docs.podman.io/en/stable/markdown/podman-healthcheck-run.1.html) passes.
- `container`: `NOTIFY_SOCKET` is passed into the container and the process inside the container needs to indicate on its own that it's ready.

**Type:** `one of "conmon", "healthy", "container"`

**Default:**

```nix
"conmon"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.podman.user`

The user under which the container should run.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.ports`

Network ports to publish from the container to the outer host.

Valid formats:

- `<ip>:<hostPort>:<containerPort>`
- `<ip>::<containerPort>`
- `<hostPort>:<containerPort>`
- `<containerPort>`

Both `hostPort` and `containerPort` can be specified as a range of ports. When specifying ranges for both, the number of container ports in the range must match the number of host ports in the range. Example: `1234-1236:1234-1236/tcp`

When specifying a range for `hostPort` only, the `containerPort` must *not* be a range. In this case, the container port is published somewhere within the specified `hostPort` range. Example: `1234-1236:1234/tcp`

Publishing a port bypasses the NixOS firewall. If the port is not supposed to be shared on the network, make sure to publish the port to localhost. Example: `127.0.0.1:1234:1234`

Refer to the [Docker engine documentation](https://docs.docker.com/engine/network/#published-ports) for full details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "127.0.0.1:8080:9000"
]
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.preRunExtraOptions`

Extra options for `podman` that go before the `run` argument.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--runtime"
  "runsc"
]
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.privileged`

Give extended privileges to the container

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.pull`

Image pull policy for the container. Must be one of: always, missing, never, newer

**Type:** `one of "always", "missing", "never", "newer"`

**Default:**

```nix
"missing"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.serviceName`

Systemd service name that manages the container

**Type:** `string`

**Default:**

```nix
"<backend>-<name>"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.tmpFs`

Attribute set of container paths to mount into a tmpfs.

Mount options for tmpfs may be passed in as a list for each path. For the full list of options, refer to the [Docker engine documentation](https://docs.docker.com/engine/storage/tmpfs/).

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/data" = [
    "noexec"
    "size=1024"
    "mode=1777"
  ];
  "/defaultData" = [ ];
}
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.user`

Override the username or UID (and optionally groupname or GID) used in the container.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"alice:users"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.volumes`

List of volumes to attach to this container.

Note that this is a list of `"src:dst"` strings to allow for `src` to refer to `/nix/store` paths, which would be difficult with an attribute set. There are also a variety of mount options available as a third field; please refer to the [docker engine documentation](https://docs.docker.com/engine/storage/volumes/) for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "volume_name:/path/inside/container"
  "/path/on/host:/path/inside/container"
]
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)

## `virtualisation.oci-containers.containers.<name>.workdir`

Override the default working directory for the container.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/hello_world"
```

**Declared in:** [nixos/modules/virtualisation/oci-containers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/oci-containers.nix)
