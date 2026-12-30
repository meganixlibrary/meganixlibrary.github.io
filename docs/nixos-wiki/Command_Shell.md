---
title: "Command Shell"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Command_Shell"
license: "MIT"
updated: "2026-07-16"
revision: 33615
categories: ["Configuration", "Software", "Shell"]
---

# Command Shell

A [shell](https://en.wikipedia.org/wiki/Unix_shell) is a program that translates text commands (like `ls`, `vim`, `reboot` etc) into instructions for your computer. The default shell on NixOS is [bash](Bash.md), but it can be easily changed.

> **Note:** [Zsh](Zsh.md) is used here as an example. You can use other shells, e.g. [Fish](Fish.md) or [Nushell](Nushell.md).

## Enable

When adding a new shell, always enable the shell system-wide, even if it's already enabled in your [Home Manager](Home_Manager.md) configuration, otherwise it won't source the necessary files.

For example, for [Zsh](Zsh.md):

`/etc/nixos/configuration.nix`
```nix
programs.zsh.enable = true;
```

## Changing the default shell

### For all users

To set a command shell as the default for all users, use the [`defaultUserShell`](https://search.nixos.org/options?query=defaultUserShell) option.

For example, to set Zsh as the default user shell for all users(including root):

`/etc/nixos/configuration.nix`
```nix
users.defaultUserShell = pkgs.zsh;
```

### For a specific user

To set a command shell as the default for a particular user, use the [`<name>.shell`](https://search.nixos.org/options?query=%3Cname%3E.shell) option.

For example, to set user "myuser"'s shell to [fish](Fish.md):

`/etc/nixos/configuration.nix`
```nix
users.users.myuser.shell = pkgs.fish;
```

You can also choose whether or not a user should use the default shell:

`/etc/nixos/configuration.nix`
```nix
users.users.myuser.useDefaultShell = true;
```

## Aliases

You can set aliases for all shells via:

`/etc/nixos/configuration.nix`
```nix
environment.shellAliases = {
  rebuild = "sudo nixos-rebuild switch --flake /etc/nixos/#nixos";
};
```

## Using a different shell in nix-shell and nix develop

By default, both `nix develop` and `nix-shell` launch an interactive bash shell. However, it is possible to configure these environments to use an alternative shell.

There are multiple approaches available:

### nix-your-shell

Refer to [nix-your-shell](https://github.com/MercuryTechnologies/nix-your-shell) for installation and usage instructions.

### any-nix-shell

Refer to [any-nix-shell](https://github.com/haslersn/any-nix-shell) for installation and usage instructions.

### Aliasing command

A simple, lightweight method is to alias the relevant commands to invoke the shell directly. For example:

`.bashrc`
```bash
alias nix-shell='nix-shell --run zsh'
nix() {
  if [[ $1 == "develop" ]]; then
    shift
    command nix develop -c zsh "$@"
  else
    command nix "$@"
  fi
}
```

There are some caveats with this approach:

- Nested shells will require you to type `exit` twice, once to leave the inner shell and once to exit the Nix shell environment itself.
- Potential for alias conflicts as overriding commands can introduce unintended side effects in scripts or other tooling that expects the standard behavior.

## Using Flakes

If you are using [Flakes](Flakes.md) with fish, the 'command-not-found' error message will not work correctly, but can be fixed by disabling the builtin Nix `command-not-found` program:[^1]

`/etc/nixos/configuration.nix`
```nix
programs.command-not-found.enable = false;
```

## See also

- [Fish](Fish.md)
- [Nushell](Nushell.md)
- [Zsh](Zsh.md)
- [Flakes](Flakes.md)

## References

[^1]: <https://github.com/NixOS/nixpkgs/issues/425613#issuecomment-3076081921>
