---
title: "pkgs.dockerTools: Environment Helpers"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#ssec-pkgs-dockerTools-helpers"
license: "MIT"
part_of: "build-helpers/images/dockertools.md"
---

# pkgs.dockerTools: Environment Helpers

When building Docker images with Nix, you might also want to add certain files that are expected to be available globally by the software you're packaging. Simple examples are the `env` utility in `/usr/bin/env`, or trusted root TLS/SSL certificates. Such files will most likely not be included if you're building a Docker image from scratch with Nix, and they might also not be included if you're starting from a Docker image that doesn't include them. The helpers in this section are packages that provide some of these commonly-needed global files.

Most of these helpers are packages, which means you have to add them to the list of contents to be included in the image (this changes depending on the function you're using to build the image). [Example 85](environment-helpers.md) and [Example 86](environment-helpers.md) show how to include these packages on `dockerTools` functions that build an image. For more details on how that works, see the documentation for the function you're using.

## usrBinEnv

This provides the `env` utility at `/usr/bin/env`. This is currently implemented by linking to the `env` binary from the `coreutils` package, but is considered an implementation detail that could change in the future.

## binSh

This provides a `/bin/sh` link to the `bash` binary from the `bash` package. Because of this, it supports cases such as running a command interactively in a container (for example by running `docker container run -it <image_name>`).

## caCertificates

This adds trusted root TLS/SSL certificates from the `cacert` package in multiple locations in an attempt to be compatible with binaries built for multiple Linux distributions. The locations currently used are:

- `/etc/ssl/certs/ca-bundle.crt`
- `/etc/ssl/certs/ca-certificates.crt`
- `/etc/pki/tls/certs/ca-bundle.crt`

## fakeNss

This is a re-export of the `fakeNss` package from Nixpkgs. See [fakeNss](../../special/fakenss.md).

## shadowSetup

This is a string containing a script that sets up files needed for [`shadow`](https://github.com/shadow-maint/shadow) to work (using the `shadow` package from Nixpkgs), and alters `PATH` to make all its utilities available in the same script. It is intended to be used with other dockerTools functions in attributes that expect scripts. After the script in `shadowSetup` runs, you'll then be able to add more commands that make use of the utilities in `shadow`, such as adding any extra users and/or groups. See [Example 87](environment-helpers.md) and [Example 88](environment-helpers.md) to better understand how to use it.

`shadowSetup` achieves a result similar to [`fakeNss`](environment-helpers.md#fakenss), but only sets up a `root` user with different values for the home directory and the shell to use, in addition to setting up files for [PAM](https://en.wikipedia.org/wiki/Linux_PAM) and a [login.defs(5)](https://man.archlinux.org/man/login.defs.5) file.

> **Caution:** Using both `fakeNss` and `shadowSetup` at the same time will either cause your build to break or produce unexpected results. Use either `fakeNss` or `shadowSetup` depending on your use case, but avoid using both.

> **Note:** When used with [`buildLayeredImage`](buildlayeredimage.md) or [`streamLayeredImage`](streamlayeredimage.md), you will have to set the `enableFakechroot` attribute to `true`, or else the script in `shadowSetup` won't run properly. See [Example 88](environment-helpers.md).

## Examples

**Example 85. Using `dockerTools`'s environment helpers with `buildImage`**

This example adds the [`binSh`](environment-helpers.md#binsh) helper to a basic Docker image built with [`dockerTools.buildImage`](buildimage.md). This helper makes it possible to enter a shell inside the container. This is the `buildImage` equivalent of [Example 86](environment-helpers.md).

```nix
{ dockerTools, hello }:
dockerTools.buildImage {
  name = "env-helpers";
  tag = "latest";

  copyToRoot = [
    hello
    dockerTools.binSh
  ];
}
```

After building the image and loading it in Docker, we can create a container based on it and enter a shell inside the container. This is made possible by `binSh`.

```shell
$ nix-build
(some output removed for clarity)
/nix/store/2p0i3i04cgjlk71hsn7ll4kxaxxiv4qg-docker-image-env-helpers.tar.gz
$ docker image load -i /nix/store/2p0i3i04cgjlk71hsn7ll4kxaxxiv4qg-docker-image-env-helpers.tar.gz
(output removed for clarity)
$ docker container run --rm -it env-helpers:latest /bin/sh
sh-5.2# help
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
(rest of output removed for clarity)
```

**Example 86. Using `dockerTools`'s environment helpers with `buildLayeredImage`**

This example adds the [`binSh`](environment-helpers.md#binsh) helper to a basic Docker image built with [`dockerTools.buildLayeredImage`](buildlayeredimage.md). This helper makes it possible to enter a shell inside the container. This is the `buildLayeredImage` equivalent of [Example 85](environment-helpers.md).

```nix
{ dockerTools, hello }:
dockerTools.buildLayeredImage {
  name = "env-helpers";
  tag = "latest";

  contents = [
    hello
    dockerTools.binSh
  ];

  config = {
    Cmd = [ "/bin/hello" ];
  };
}
```

After building the image and loading it in Docker, we can create a container based on it and enter a shell inside the container. This is made possible by `binSh`.

```shell
$ nix-build
(some output removed for clarity)
/nix/store/rpf47f4z5b9qr4db4ach9yr4b85hjhxq-env-helpers.tar.gz
$ docker image load -i /nix/store/rpf47f4z5b9qr4db4ach9yr4b85hjhxq-env-helpers.tar.gz
(output removed for clarity)
$ docker container run --rm -it env-helpers:latest /bin/sh
sh-5.2# help
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
(rest of output removed for clarity)
```

**Example 87. Using `dockerTools.shadowSetup` with `dockerTools.buildImage`**

This is an example that shows how to use `shadowSetup` with `dockerTools.buildImage`. Note that the extra script in `runAsRoot` uses `groupadd` and `useradd`, which are binaries provided by the `shadow` package. These binaries are added to the `PATH` by the `shadowSetup` script, but only for the duration of `runAsRoot`.

```nix
{ dockerTools, hello }:
dockerTools.buildImage {
  name = "shadow-basic";
  tag = "latest";

  copyToRoot = [ hello ];

  runAsRoot = ''
    ${dockerTools.shadowSetup}
    groupadd -r hello
    useradd -r -g hello hello
    mkdir /data
    chown hello:hello /data
  '';

  config = {
    Cmd = [ "/bin/hello" ];
    WorkingDir = "/data";
  };
}
```

**Example 88. Using `dockerTools.shadowSetup` with `dockerTools.buildLayeredImage`**

It accomplishes the same thing as [Example 87](environment-helpers.md), but using `buildLayeredImage` instead.

Note that the extra script in `fakeRootCommands` uses `groupadd` and `useradd`, which are binaries provided by the `shadow` package. These binaries are added to the `PATH` by the `shadowSetup` script, but only for the duration of `fakeRootCommands`.

```nix
{ dockerTools, hello }:
dockerTools.buildLayeredImage {
  name = "shadow-basic";
  tag = "latest";

  contents = [ hello ];

  fakeRootCommands = ''
    ${dockerTools.shadowSetup}
    groupadd -r hello
    useradd -r -g hello hello
    mkdir /data
    chown hello:hello /data
  '';
  enableFakechroot = true;

  config = {
    Cmd = [ "/bin/hello" ];
    WorkingDir = "/data";
  };
}
```
