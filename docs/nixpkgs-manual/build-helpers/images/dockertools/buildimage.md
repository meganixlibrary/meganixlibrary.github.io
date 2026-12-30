---
title: "pkgs.dockerTools: buildImage"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#ssec-pkgs-dockerTools-buildImage"
license: "MIT"
part_of: "build-helpers/images/dockertools.md"
---

# pkgs.dockerTools: buildImage

This function builds a Docker-compatible repository tarball containing a single image. As such, the result is suitable for being loaded in Docker with `docker image load` (see [Example 70](buildimage.md#examples) for how to do this).

This function will create a single layer for all files (and dependencies) that are specified in its argument. Only new dependencies that are not already in the existing layers will be copied. If you prefer to create multiple layers for the files and dependencies you want to add to the image, see [the section called “buildLayeredImage”](buildlayeredimage.md) or [the section called “streamLayeredImage”](streamlayeredimage.md) instead.

This function allows a script to be run during the layer generation process, allowing custom behaviour to affect the final results of the image (see the documentation of the `runAsRoot` and `extraCommands` attributes).

The resulting repository tarball will list a single image as specified by the `name` and `tag` attributes. By default, that image will use a static creation date (see documentation for the `created` attribute). This allows `buildImage` to produce reproducible images.

> **Tip:** When running an image built with `buildImage`, you might encounter certain errors depending on what you included in the image, especially if you did not start with any base image.
>
> If you encounter errors similar to `getProtocolByName: does not exist (no such protocol name: tcp)`, you may need to add the contents of `pkgs.iana-etc` in the `copyToRoot` attribute. Similarly, if you encounter errors similar to `Error_Protocol ("certificate has unknown CA",True,UnknownCa)`, you may need to add the contents of `pkgs.cacert` in the `copyToRoot` attribute.

## Inputs

`buildImage` expects an argument with the following attributes:

- `name` (String)

  The name of the generated image.

- `tag` (String or Null; *optional*)

  Tag of the generated image. If `null`, the hash of the nix derivation will be used as the tag.

  *Default value:* `null`.

- `fromImage` (Path or Null; *optional*)

  The repository tarball of an image to be used as the base for the generated image. It must be a valid Docker image, such as one exported by `docker image save`, or another image built with the `dockerTools` utility functions. This can be seen as an equivalent of `FROM fromImage` in a `Dockerfile`. A value of `null` can be seen as an equivalent of `FROM scratch`.

  If specified, the layer created by `buildImage` will be appended to the layers defined in the base image, resulting in an image with at least two layers (one or more layers from the base image and the layer created by `buildImage`). Otherwise, the resulting image will contain the single layer created by `buildImage`.

  > **Note:** Only **Env** configuration is inherited from the base image.

  *Default value:* `null`.

- `fromImageName` (String or Null; *optional*)

  Used to specify the image within the repository tarball in case it contains multiple images. A value of `null` means that `buildImage` will use the first image available in the repository.

  > **Note:** This must be used with `fromImageTag`. Using only `fromImageName` without `fromImageTag` will make `buildImage` use the first image available in the repository.

  *Default value:* `null`.

- `fromImageTag` (String or Null; *optional*)

  Used to specify the image within the repository tarball in case it contains multiple images. A value of `null` means that `buildImage` will use the first image available in the repository.

  > **Note:** This must be used with `fromImageName`. Using only `fromImageTag` without `fromImageName` will make `buildImage` use the first image available in the repository.

  *Default value:* `null`.

- `copyToRoot` (Path, List of Paths, or Null; *optional*)

  Files to add to the generated image. Anything that coerces to a path (e.g. a derivation) can also be used. This can be seen as an equivalent of `ADD contents/ /` in a `Dockerfile`.

  *Default value:* `null`.

- `keepContentsDirlinks` (Boolean; *optional*)

  When adding files to the generated image (as specified by `copyToRoot`), this attribute controls whether to preserve symlinks to directories. If `false`, the symlinks will be transformed into directories. This behaves the same as `rsync -k` when `keepContentsDirlinks` is `false`, and the same as `rsync -K` when `keepContentsDirlinks` is `true`.

  *Default value:* `false`.

- `runAsRoot` (String or Null; *optional*)

  A bash script that will run as root inside a VM that contains the existing layers of the base image and the new generated layer (including the files from `copyToRoot`). The script will be run with a working directory of `/`. This can be seen as an equivalent of `RUN ...` in a `Dockerfile`. A value of `null` means that this step in the image generation process will be skipped.

  See [Example 71](buildimage.md#examples) for how to work with this attribute.

  > **Caution:** Using this attribute requires the `kvm` device to be available, see [`system-features`](https://nixos.org/manual/nix/stable/command-ref/conf-file.html#conf-system-features). If the `kvm` device isn't available, you should consider using [`buildLayeredImage`](buildlayeredimage.md) or [`streamLayeredImage`](streamlayeredimage.md) instead. Those functions allow scripts to be run as root without access to the `kvm` device.

  > **Note:** At the time the script in `runAsRoot` is run, the files specified directly in `copyToRoot` will be present in the VM, but their dependencies might not be there yet. Copying their dependencies into the generated image is a step that happens after `runAsRoot` finishes running.

  *Default value:* `null`.

- `extraCommands` (String; *optional*)

  A bash script that will run before the layer created by `buildImage` is finalised. The script will be run on some (opaque) working directory which will become `/` once the layer is created. This is similar to `runAsRoot`, but the script specified in `extraCommands` is **not** run as root, and does not involve creating a VM. It is simply run as part of building the derivation that outputs the layer created by `buildImage`.

  See [Example 72](buildimage.md#examples) for how to work with this attribute, and subtle differences compared to `runAsRoot`.

  *Default value:* `""`.

- `config` (Attribute Set or Null; *optional*)

  Used to specify the configuration of the containers that will be started off the generated image. Must be an attribute set, with each attribute as listed in the [Docker Image Specification v1.3.1](https://github.com/moby/docker-image-spec/blob/v1.3.1/spec.md#image-json-field-descriptions).

  *Default value:* `null`.

- `architecture` (String; *optional*)

  Used to specify the image architecture. This is useful for multi-architecture builds that don't need cross compiling. If specified, its value should follow the [OCI Image Configuration Specification](https://github.com/opencontainers/image-spec/blob/v1.1.1/config.md#properties), which should still be compatible with Docker. According to the linked specification, all possible values for `$GOARCH` in [the Go docs](https://go.dev/doc/install/source#environment) should be valid, but will commonly be one of `386`, `amd64`, `arm`, or `arm64`.

  *Default value:* the same value from `pkgs.go.GOARCH`.

- `diskSize` (Number; *optional*)

  Controls the disk size in MiB (1024x1024 bytes) of the VM used to run the script specified in `runAsRoot`. This attribute is ignored if `runAsRoot` is `null`.

  *Default value:* 1024.

- `buildVMMemorySize` (Number; *optional*)

  Controls the amount of memory in MiB (1024x1024 bytes) provisioned for the VM used to run the script specified in `runAsRoot`. This attribute is ignored if `runAsRoot` is `null`.

  *Default value:* 512.

- `created` (String; *optional*)

  Specifies the time of creation of the generated image. This should be either a date and time formatted according to [ISO-8601](https://en.wikipedia.org/wiki/ISO_8601) or `"now"`, in which case `buildImage` will use the current date.

  See [Example 73](buildimage.md#examples) for how to use `"now"`.

  > **Caution:** Using `"now"` means that the generated image will not be reproducible anymore (because the date will always change whenever it's built).

  *Default value:* `"1970-01-01T00:00:01Z"`.

- `uid` (Number; *optional*)

  The uid of the user that will own the files packed in the new layer built by `buildImage`.

  *Default value:* 0.

- `gid` (Number; *optional*)

  The gid of the group that will own the files packed in the new layer built by `buildImage`.

  *Default value:* 0.

- `compressor` (String; *optional*)

  Selects the algorithm used to compress the image.

  *Default value:* `"gz"`.\
  *Possible values:* `"none"`, `"gz"`, `"zstd"`.

- `includeNixDB` (Boolean; *optional*)

  Populate the nix database in the image with the dependencies of `copyToRoot`. The main purpose is to be able to use nix commands in the container.

  > **Caution:** Be careful since this doesn't work well in combination with `fromImage`. In particular, in a multi-layered image, only the Nix paths from the lower image will be in the database.
  >
  > This also neglects to register the store paths that are pulled into the image as a dependency of one of the other values, but aren't a dependency of `copyToRoot`.

  *Default value:* `false`.

- `meta` (Attribute Set)

  The `meta` attribute of the resulting derivation, as in `stdenv.mkDerivation`. Accepts `description`, `maintainers` and any other `meta` attributes.

- `contents` **DEPRECATED**

  This attribute is deprecated, and users are encouraged to use `copyToRoot` instead.

## Passthru outputs

`buildImage` defines a few [`passthru`](../../../stdenv/passthru.md) attributes:

- `buildArgs` (Attribute Set)

  The argument passed to `buildImage` itself. This exposes all attributes specified in the argument, as described above.

- `layer` (Attribute Set)

  The derivation with the layer created by `buildImage`. This allows easier inspection of the contents added by `buildImage` in the generated image.

- `imageTag` (String)

  The tag of the generated image. This is useful if no tag was specified in the attributes of the argument to `buildImage`, because an automatic tag will be used instead. `imageTag` contains the value of the tag used in this case.

## Examples

**Example 70. Building a Docker image**

The following package builds a Docker image that runs the `redis-server` executable from the `redis` package. The Docker image will have name `redis` and tag `latest`.

```nix
{
  dockerTools,
  buildEnv,
  redis,
}:
dockerTools.buildImage {
  name = "redis";
  tag = "latest";

  copyToRoot = buildEnv {
    name = "image-root";
    paths = [ redis ];
    pathsToLink = [ "/bin" ];
  };

  runAsRoot = ''
    mkdir -p /data
  '';

  config = {
    Cmd = [ "/bin/redis-server" ];
    WorkingDir = "/data";
    Volumes = {
      "/data" = { };
    };
  };
}
```

The result of building this package is a `.tar.gz` file that can be loaded into Docker:

```shell
$ nix-build
(some output removed for clarity)
building '/nix/store/yw0adm4wpsw1w6j4fb5hy25b3arr9s1v-docker-image-redis.tar.gz.drv'...
Adding layer...
tar: Removing leading `/' from member names
Adding meta...
Cooking the image...
Finished.
/nix/store/p4dsg62inh9d2ksy3c7bv58xa851dasr-docker-image-redis.tar.gz

$ docker image load -i /nix/store/p4dsg62inh9d2ksy3c7bv58xa851dasr-docker-image-redis.tar.gz
(some output removed for clarity)
Loaded image: redis:latest
```

**Example 71. Building a Docker image with `runAsRoot`**

The following package builds a Docker image with the `hello` executable from the `hello` package. It uses `runAsRoot` to create a directory and a file inside the image.

This works the same as [Example 72](buildimage.md#examples), but uses `runAsRoot` instead of `extraCommands`.

```nix
{
  dockerTools,
  buildEnv,
  hello,
}:
dockerTools.buildImage {
  name = "hello";
  tag = "latest";

  copyToRoot = buildEnv {
    name = "image-root";
    paths = [ hello ];
    pathsToLink = [ "/bin" ];
  };

  runAsRoot = ''
    mkdir -p /data
    echo "some content" > my-file
  '';

  config = {
    Cmd = [ "/bin/hello" ];
    WorkingDir = "/data";
  };
}
```

**Example 72. Building a Docker image with `extraCommands`**

The following package builds a Docker image with the `hello` executable from the `hello` package. It uses `extraCommands` to create a directory and a file inside the image.

This works the same as [Example 71](buildimage.md#examples), but uses `extraCommands` instead of `runAsRoot`. Note that with `extraCommands`, we can't directly reference `/` and must create files and directories as if we were already on `/`.

```nix
{
  dockerTools,
  buildEnv,
  hello,
}:
dockerTools.buildImage {
  name = "hello";
  tag = "latest";

  copyToRoot = buildEnv {
    name = "image-root";
    paths = [ hello ];
    pathsToLink = [ "/bin" ];
  };

  extraCommands = ''
    mkdir -p data
    echo "some content" > my-file
  '';

  config = {
    Cmd = [ "/bin/hello" ];
    WorkingDir = "/data";
  };
}
```

**Example 73. Building a Docker image with a creation date set to the current time**

Note that using a value of `"now"` in the `created` attribute will break reproducibility.

```nix
{
  dockerTools,
  buildEnv,
  hello,
}:
dockerTools.buildImage {
  name = "hello";
  tag = "latest";

  created = "now";

  copyToRoot = buildEnv {
    name = "image-root";
    paths = [ hello ];
    pathsToLink = [ "/bin" ];
  };

  config.Cmd = [ "/bin/hello" ];
}
```

After importing the generated repository tarball with Docker, its CLI will display a reasonable date and sort the images as expected:

```shell
$ docker image ls
REPOSITORY   TAG      IMAGE ID       CREATED              SIZE
hello        latest   de2bf4786de6   About a minute ago   25.2MB
```
