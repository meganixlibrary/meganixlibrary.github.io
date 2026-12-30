---
title: "pkgs.dockerTools: streamLayeredImage"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#ssec-pkgs-dockerTools-streamLayeredImage"
license: "MIT"
part_of: "build-helpers/images/dockertools.md"
---

# pkgs.dockerTools: streamLayeredImage

`streamLayeredImage` builds a **script** which, when run, will stream to stdout a Docker-compatible repository tarball containing a single image, using multiple layers to improve sharing between images. This means that `streamLayeredImage` does not output an image into the Nix store, but only a script that builds the image, saving on IO and disk/cache space, particularly with large images.

You can load the result of this function in Docker with `docker image load`. See [Example 75](streamlayeredimage.md) to see how to do that.

For this function, you specify a [store path](https://nixos.org/manual/nix/stable/store/store-path) or a list of store paths to be added to the image, and the functions will automatically include any dependencies of those paths in the image. The function will attempt to create one layer per object in the Nix store that needs to be added to the image. In case there are more objects to include than available layers, the function will put the most ["popular"](https://github.com/NixOS/nixpkgs/tree/release-23.11/pkgs/build-support/references-by-popularity) objects in their own layers, and group all remaining objects into a single layer.

An additional layer will be created with symlinks to the store paths you specified to be included in the image. These symlinks are built with [`symlinkJoin`](../../trivial-build-helpers.md#symlinkjoin), so they will be included in the root of the image. See [Example 76](streamlayeredimage.md) to understand how these symlinks are laid out in the generated image.

`streamLayeredImage` allows scripts to be run when creating the additional layer with symlinks, allowing custom behaviour to affect the final results of the image (see the documentation of the `extraCommands` and `fakeRootCommands` attributes).

The resulting repository tarball will list a single image as specified by the `name` and `tag` attributes. By default, that image will use a static creation date (see documentation for the `created` and `mtime` attributes). This allows the function to produce reproducible images.

## Inputs

`streamLayeredImage` expects one argument with the following attributes:

- `name` (String)

  The name of the generated image.

- `tag` (String or Null; *optional*)

  Tag of the generated image. If `null`, the hash of the nix derivation will be used as the tag.

  *Default value:* `null`.

- `fromImage`(Path or Null; *optional*)

  The repository tarball of an image to be used as the base for the generated image. It must be a valid Docker image, such as one exported by `docker image save`, or another image built with the `dockerTools` utility functions. This can be seen as an equivalent of `FROM fromImage` in a `Dockerfile`. A value of `null` can be seen as an equivalent of `FROM scratch`.

  If specified, the created layers will be appended to the layers defined in the base image.

  *Default value:* `null`.

- `contents` (Path or List of Paths; *optional*)

  Directories whose contents will be added to the generated image. Things that coerce to paths (e.g. a derivation) can also be used. This can be seen as an equivalent of `ADD contents/ /` in a `Dockerfile`.

  All the contents specified by `contents` will be added as a final layer in the generated image. They will be added as links to the actual files (e.g., links to the store paths). The actual files will be added in previous layers.

  *Default value:* `[]`

- `config` (Attribute Set or Null; *optional*)

  Used to specify the configuration of the containers that will be started off the generated image. Must be an attribute set, with each attribute as listed in the [Docker Image Specification v1.3.0](https://github.com/moby/moby/blob/46f7ab808b9504d735d600e259ca0723f76fb164/image/spec/spec.md#image-json-field-descriptions).

  If any packages are used directly in `config`, they will be automatically included in the generated image. See [Example 77](streamlayeredimage.md) for an example.

  *Default value:* `null`.

- `architecture` (String; *optional*)

  Used to specify the image architecture. This is useful for multi-architecture builds that don't need cross compiling. If specified, its value should follow the [OCI Image Configuration Specification](https://github.com/opencontainers/image-spec/blob/main/config.md#properties), which should still be compatible with Docker. According to the linked specification, all possible values for `$GOARCH` in [the Go docs](https://go.dev/doc/install/source#environment) should be valid, but will commonly be one of `386`, `amd64`, `arm`, or `arm64`.

  *Default value:* the same value from `pkgs.go.GOARCH`.

- `created` (String; *optional*)

  Specifies the time of creation of the generated image. This date will be used for the image metadata. This should be either a date and time formatted according to [ISO-8601](https://en.wikipedia.org/wiki/ISO_8601) or `"now"`, in which case the current date will be used.

  > **Caution:** Using `"now"` means that the generated image will not be reproducible anymore (because the date will always change whenever it's built).

  *Default value:* `"1970-01-01T00:00:01Z"`.

- `mtime` (String; *optional*)

  Specifies the time used for the modification timestamp of files within the layers of the generated image. This should be either a date and time formatted according to [ISO-8601](https://en.wikipedia.org/wiki/ISO_8601) or `"now"`, in which case the current date will be used.

  > **Caution:** Using a non-constant date will cause built layers to have a different hash each time, preventing deduplication. Using `"now"` also means that the generated image will not be reproducible anymore (because the date will always change whenever it's built).

  *Default value:* `"1970-01-01T00:00:01Z"`.

- `uid` (Number; *optional*) `gid` (Number; *optional*) `uname` (String; *optional*) `gname` (String; *optional*)

  Credentials for Nix store ownership. Can be overridden to, e.g., `1000` / `1000` / `"user"` / `"user"` to enable building a container where Nix can be used as an unprivileged user in single-user mode.

  *Default value:* `0` / `0` / `"root"` / `"root"`

- `maxLayers` (Number; *optional*)

  The maximum number of layers that will be used by the generated image. If a `fromImage` was specified, the number of layers used by `fromImage` will be subtracted from `maxLayers` to ensure that the image generated will have at most `maxLayers`.

  > **Caution:** Depending on the tool/runtime where the image will be used, there might be a limit to the number of layers that an image can have. For Docker, see [this issue on GitHub](https://github.com/docker/docs/issues/8230).

  *Default value:* 100.

- `extraCommands` (String; *optional*)

  A bash script that will run in the context of the layer created with the contents specified by `contents`. At the moment this script runs, only the contents directly specified by `contents` will be available as links.

  *Default value:* `""`.

- `fakeRootCommands` (String; *optional*)

  A bash script that will run in the context of the layer created with the contents specified by `contents`. During the process to generate that layer, the script in `extraCommands` will be run first, if specified. After that, a fakeroot(1) environment will be entered. The script specified in `fakeRootCommands` runs inside the fakeroot environment, and the layer is then generated from the view of the files inside the fakeroot environment.

  This is useful to change the owners of the files in the layer (by running `chown`, for example), or performing any other privileged operations related to file manipulation (by default, all files in the layer will be owned by root, and the build environment doesn't have enough privileges to directly perform privileged operations on these files).

  For more details, see the manpage for fakeroot(1).

  > **Caution:** Due to how fakeroot works, static binaries cannot perform privileged file operations in `fakeRootCommands`, unless `enableFakechroot` is set to `true`.

  *Default value:* `""`.

- `enableFakechroot` (Boolean; *optional*)

  By default, the script specified in `fakeRootCommands` only runs inside a fakeroot environment. If `enableFakechroot` is `true`, a more complete chroot environment will be created using [`proot`](https://proot-me.github.io/) before running the script in `fakeRootCommands`. Files in the Nix store will be available. This allows scripts that perform installation in `/` to work as expected. This can be seen as an equivalent of `RUN ...` in a `Dockerfile`.

  *Default value:* `false`

- `includeStorePaths` (Boolean; *optional*)

  The files specified in `contents` are put into layers in the generated image. If `includeStorePaths` is `false`, the actual files will not be included in the generated image, and only links to them will be added instead. It is **not recommended** to set this to `false` unless you have other tooling to insert the store paths via other means (such as bind mounting the host store) when running containers with the generated image. If you don't provide any extra tooling, the generated image won't run properly.

  See [Example 76](streamlayeredimage.md) to understand the impact of setting `includeStorePaths` to `false`.

  *Default value:* `true`

- `includeNixDB` (Boolean; *optional*)

  Populate the nix database in the image with the dependencies of `copyToRoot`. The main purpose is to be able to use nix commands in the container.

  > **Caution:** Be careful since this doesn't work well in combination with `fromImage`. In particular, in a multi-layered image, only the Nix paths from the lower image will be in the database.
  >
  > This also neglects to register the store paths that are pulled into the image as a dependency of one of the other values, but aren't a dependency of `copyToRoot`.

  *Default value:* `false`.

- `meta` (Attribute Set)

  The `meta` attribute of the resulting derivation, as in `stdenv.mkDerivation`. Accepts `description`, `maintainers` and any other `meta` attributes.

- `passthru` (Attribute Set; *optional*)

  Use this to pass any attributes as [`passthru`](../../../stdenv/passthru.md) for the resulting derivation.

  *Default value:* `{}`

## Passthru outputs

`streamLayeredImage` also defines its own [`passthru`](../../../stdenv/passthru.md) attributes:

- `imageTag` (String)

  The tag of the generated image. This is useful if no tag was specified in the attributes of the argument to the function, because an automatic tag will be used instead. `imageTag` contains the value of the tag used in this case.

## Examples

**Example 75. Streaming a layered Docker image**

The following package builds a **script** which, when run, will stream a layered Docker image that runs the `hello` executable from the `hello` package. The Docker image will have name `hello` and tag `latest`.

```nix
{ dockerTools, hello }:
dockerTools.streamLayeredImage {
  name = "hello";
  tag = "latest";

  contents = [ hello ];

  config.Cmd = [ "/bin/hello" ];
}
```

The result of building this package is a script. Running this script and piping it into `docker image load` gives you the same image that was built in [Example 74](buildlayeredimage.md). Note that in this case, the image is never added to the Nix store, but instead streamed directly into Docker.

```shell
$ nix-build
(output removed for clarity)
/nix/store/wsz2xl8ckxnlb769irvq6jv1280dfvxd-stream-hello

$ /nix/store/wsz2xl8ckxnlb769irvq6jv1280dfvxd-stream-hello | docker image load
No 'fromImage' provided
Creating layer 1 from paths: ['/nix/store/i93s7xxblavsacpy82zdbn4kplsyq48l-libunistring-1.1']
Creating layer 2 from paths: ['/nix/store/ji01n9vinnj22nbrb86nx8a1ssgpilx8-libidn2-2.3.4']
Creating layer 3 from paths: ['/nix/store/ldrslljw4rg026nw06gyrdwl78k77vyq-xgcc-12.3.0-libgcc']
Creating layer 4 from paths: ['/nix/store/9y8pmvk8gdwwznmkzxa6pwyah52xy3nk-glibc-2.38-27']
Creating layer 5 from paths: ['/nix/store/zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1']
Creating layer 6 with customisation...
Adding manifests...
Done.
(some output removed for clarity)
Loaded image: hello:latest
```

**Example 76. Exploring the layers in an image built with `streamLayeredImage`**

Assume the following package, which builds a layered Docker image with the `hello` package.

```nix
{ dockerTools, hello }:
dockerTools.streamLayeredImage {
  name = "hello";
  contents = [ hello ];
}
```

The `hello` package depends on 4 other packages:

```shell
$ nix-store --query -R $(nix-build -A hello)
/nix/store/i93s7xxblavsacpy82zdbn4kplsyq48l-libunistring-1.1
/nix/store/ji01n9vinnj22nbrb86nx8a1ssgpilx8-libidn2-2.3.4
/nix/store/ldrslljw4rg026nw06gyrdwl78k77vyq-xgcc-12.3.0-libgcc
/nix/store/9y8pmvk8gdwwznmkzxa6pwyah52xy3nk-glibc-2.38-27
/nix/store/zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1
```

This means that all these packages will be included in the image generated by `streamLayeredImage`. It will put each package in its own layer, for a total of 5 layers with actual files in them. A final layer will be created only with symlinks for the `hello` package.

The image generated will have the following directory structure (some directories were collapsed for readability):

```
├── bin
│   └── hello → /nix/store/zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1/bin/hello
├── nix
│   └── store
│       ├─⊕ 9y8pmvk8gdwwznmkzxa6pwyah52xy3nk-glibc-2.38-27
│       ├─⊕ i93s7xxblavsacpy82zdbn4kplsyq48l-libunistring-1.1
│       ├─⊕ ji01n9vinnj22nbrb86nx8a1ssgpilx8-libidn2-2.3.4
│       ├─⊕ ldrslljw4rg026nw06gyrdwl78k77vyq-xgcc-12.3.0-libgcc
│       └─⊕ zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1
└── share
    ├── info
    │   └── hello.info → /nix/store/zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1/share/info/hello.info
    ├─⊕ locale
    └── man
        └── man1
            └── hello.1.gz → /nix/store/zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1/share/man/man1/hello.1.gz
```

Each of the packages in `/nix/store` comes from a layer in the image. The final layer adds the `/bin` and `/share` directories, but they only contain links to the actual files in `/nix/store`.

If our package sets `includeStorePaths` to `false`, we'll end up with only the final layer with the links, but the actual files won't exist in the image:

```nix
{ dockerTools, hello }:
dockerTools.streamLayeredImage {
  name = "hello";
  contents = [ hello ];
  includeStorePaths = false;
}
```

After building this package, the image will have the following directory structure:

```
├── bin
│   └── hello → /nix/store/zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1/bin/hello
└── share
    ├── info
    │   └── hello.info → /nix/store/zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1/share/info/hello.info
    ├─⊕ locale
    └── man
        └── man1
            └── hello.1.gz → /nix/store/zhl06z4lrfrkw5rp0hnjjfrgsclzvxpm-hello-2.12.1/share/man/man1/hello.1.gz
```

Note how the links point to paths in `/nix/store`, but they're not included in the image itself. This is why you need extra tooling when using `includeStorePaths`: a container created from such image won't find any of the files it needs to run otherwise.

**Example 77. Building a layered Docker image with packages directly in `config`**

The closure of `config` is automatically included in the generated image. The following package shows a more compact way to create the same output generated in [Example 75](streamlayeredimage.md).

```nix
{
  dockerTools,
  hello,
  lib,
}:
dockerTools.streamLayeredImage {
  name = "hello";
  tag = "latest";
  config.Cmd = [ "${lib.getExe hello}" ];
}
```
