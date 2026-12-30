---
title: "Install Nix"
source: "nix-dev"
url: "https://nix.dev/install-nix.html"
license: "CC-BY-SA-4.0"
---

# Install Nix

**Linux**

On Linux running systemd on 64-bit Intel, AMD, or ARM (`x86_64`, `aarch64`), use the [Nix Installer](https://github.com/NixOS/nix-installer) for the recommended [multi-user installation](https://nix.dev/manual/nix/stable/installation/multi-user.html).

```shell-session
$ curl -sSfL https://channels.nixos.org/nix-latest/nix-installer | sh -s -- install
```

For a [single-user installation](https://nix.dev/manual/nix/stable/installation/single-user.html), or on other processors Nix supports, see the [shell installer instructions](https://nix.dev/manual/nix/stable/installation/installing-binary). The shell installer may require first installing `xz-utils` to unpack Nix.

On Arch Linux, you can [install Nix through `pacman`](https://wiki.archlinux.org/title/Nix#Installation).

On Fedora, you can [install Nix via `dnf`](https://src.fedoraproject.org/rpms/nix).

**macOS**

On macOS with Apple Silicon (`aarch64`), use the [Nix Installer](https://github.com/NixOS/nix-installer) for the recommended [multi-user installation](https://nix.dev/manual/nix/stable/installation/multi-user.html).

```shell-session
$ curl -sSfL https://channels.nixos.org/nix-latest/nix-installer | sh -s -- install
```

> **Note:** Intel Macs (`x86_64-darwin`) are not supported since [Nix 2.36](https://nix.dev/manual/nix/latest/release-notes/rl-2.36) and [Nixpkgs 26.11](https://nixos.org/manual/nixpkgs/stable/release-notes#x86_64-darwin-26.11).

**Windows (WSL2)**

[Install a Linux distribution with WSL2](https://learn.microsoft.com/en-us/windows/wsl/install), then follow the Linux instructions.

> **Note:** WSL1 is not supported.

**Docker**

Start a Docker shell with Nix:

```shell-session
$ docker run -it nixos/nix
```

Or start a Docker shell with Nix exposing a `workdir` directory:

```shell-session
$ mkdir workdir
$ docker run -it -v $(pwd)/workdir:/workdir nixos/nix
```

The `workdir` example from above can also be used to start hacking on Nixpkgs:

```shell-session
$ git clone git@github.com:NixOS/nixpkgs
$ docker run -it -v $(pwd)/nixpkgs:/nixpkgs nixos/nix
bash-5.1# nix-build -I nixpkgs=/nixpkgs -A hello
bash-5.1# find ./result # this symlink points to the build package
```

## Verify installation

Check the installation by opening **a new terminal** and typing:

```shell-session
$ nix --version
nix (Nix) 2.11.0
```
