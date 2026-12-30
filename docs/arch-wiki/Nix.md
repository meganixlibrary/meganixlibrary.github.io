---
title: "Nix"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Nix"
license: "GFDL-1.3-or-later"
categories: ["Package manager"]
revision: 875918
updated: "2026-05-20"
---

# Nix

[Nix](https://en.wikipedia.org/wiki/Nix_%28package_manager%29) is a purely functional package manager that aims to make package management [reproducible, declarative and reliable](https://nixos.org).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [nix](https://archlinux.org/packages/?name=nix) package.

## Configuration

To have the Nix daemon launched at boot time, [enable](Help/Reading.md#control-of-systemd-units) `nix-daemon.service`.

Add a [channel](https://wiki.nixos.org/wiki/Channel_branches) and update it.

```
$ nix-channel --add https://channels.nixos.org/nixpkgs-unstable
$ nix-channel --update
```

## Usage

With the shell configured, the following should install *hello* into your updated PATH:

```
$ nix-env -iA nixpkgs.hello
```

The binary itself will be located at `/nix/store/[hash]-hello-[version]/bin/hello`.

Run `hello` and make sure it is in the right PATH. If it works, you can remove it:

```
$ nix-env --uninstall hello
```

Or you can check the list of installed programs:

```
$ nix-env --query
```

You can also list generations:

```
$ nix-env --list-generations
```

See [nix-env(1)](https://man.archlinux.org/man/nix-env.1) for more detailed information.

## Tips and tricks

### Declarative management of software installation and configuration

[Home Manager](https://github.com/nix-community/home-manager) provides a system for managing a [user environment](https://wiki.nixos.org/wiki/User_Environment) with Nix.

It lets you

- install software declaratively in your [user profile](https://nix.dev/manual/nix/latest/package-management/profiles), rather than using `nix-env`
- manage [dotfiles](Dotfiles.md) in the home directory of your user.

See [Home Manager Manual](https://nix-community.github.io/home-manager/) and the [Nixos Wiki page](https://wiki.nixos.org/wiki/Home_Manager) for the installation and configuration guide.

### Max jobs

By default, nix only uses one builder. The following will allow nix to use as many jobs as the number of CPUs:

`/etc/nix/nix.conf`
```
max-jobs = auto
```

### Graphical acceleration

To run OpenGL and Vulkan applications, use [NixGL](https://github.com/nix-community/nixGL).

### Desktop integration

For integrating Nix applications with your desktop environment, add the `~/.nix-profile/share` directory to your `$XDG_DATA_DIRS`, for instance using `export XDG_DATA_DIRS=$HOME/.nix-profile/share:$XDG_DATA_DIRS`.

### Zsh integration for nix-shell

`nix-shell` starts [Bash](Bash.md) by default. [zsh-nix-shell](https://aur.archlinux.org/packages/zsh-nix-shell/) (AUR) lets you use [Zsh](Zsh.md) as the default shell in a `nix-shell` environment. Some prompt plugins such as [zsh-theme-powerlevel10k](https://aur.archlinux.org/packages/zsh-theme-powerlevel10k/) (AUR) and [zsh-pure-prompt](https://aur.archlinux.org/packages/zsh-pure-prompt/) (AUR) provide a `nix-shell` indicator.

## Command completion

### Zsh

[nix-zsh-completions](https://aur.archlinux.org/packages/nix-zsh-completions/) (AUR) provides Zsh completions for nix commands such as `nix-env` and `nix-shell`.

## Troubleshooting

### Too many open files

Some builds may run into an error such as:

```
error: opening directory '/nix/store/...': Too many open files
```

[Edit](Systemd.md#editing-provided-units) `nix-daemon.service` and increase the file limit:

```
[Service]
LimitNOFILE=65536
```

### Warning message about root user channels

If you get this error while using Nix:

```
warning: Nix search path entry '/nix/var/nix/profiles/per-user/root/channels' does not exist, ignoring
```

The root user will need to update their channels:

```
# nix-channel --update
```

### Sandbox build issues

#### Other sandbox issues

```
error: while setting up the build environment: mounting /proc: Operation not permitted
error: program '/usr/bin/nix-env' failed with exit code 1

1: package 'utils' in options("defaultPackages") was not found
2: package 'stats' in options("defaultPackages") was not found
Error: .onLoad failed in loadNamespace() for 'utils', details:
 call: system(paste(which, shQuote(names[i])), intern = TRUE, ignore.stderr = TRUE)
 error: cannot popen '/nix/store/fnkvlbls29d01jcx3wsdnhykyrl7087r-which-2.21/bin/which 'uname' 2>/dev/null', probable reason 'Cannot allocate memory'
```

The issue is known upstream: [#2311](https://github.com/NixOS/nix/issues/2311), [#3000](https://github.com/NixOS/nix/issues/3000), and [#4636](https://github.com/NixOS/nix/issues/4636).

> **Warning:** It is generally not recommended to disable sandboxing as it pollutes the build environment and could possibly cause more build errors. Anything from `nixpkgs` expects to be built with the sandbox on.

The most common fix is to disable sandboxing in the configuration file:

`/etc/nix/nix.conf`
```
# disable sandboxing
sandbox = false
```

Then [restart](Help/Reading.md#control-of-systemd-units) the `nix-daemon.service`.

### Locale warnings

The [Nixos wiki](https://wiki.nixos.org/wiki/Locales) recommends running `export LOCALE_ARCHIVE=/usr/lib/locale/locale-archive`. Alternatively, export the environment variable `LC_ALL=C`.

## See also

- [Upstream Wiki](https://wiki.nixos.org/wiki/Nix)
- [Nix Package Manager Guide](https://nix.dev/manual/nix/)
