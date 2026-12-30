---
title: "User management"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/User_management"
license: "MIT"
updated: "2025-05-22"
revision: 21736
categories: ["Configuration", "NixOS Manual"]
---

# User management

On NixOS, system users and their properties are declaratively managed through the [`users.users`](https://search.nixos.org/options?show=users.users) and [`users.groups`](https://search.nixos.org/options?show=users.groups) options in the NixOS configuration.

For additional details, refer to [NixOS Manual: Chapter - User Management](https://nixos.org/manual/nixos/stable/#sec-user-management).

> **Note:** The option `users.users` has an alias `users.extraUsers`, and similarly, `users.groups` can also be referred to as `users.extraGroups`.

## User Password

> **Warning:** Avoid publishing hashed passwords, as they still pose a security risk if exposed. Consider using [Agenix](Agenix.md) or [sops-nix](https://github.com/Mic92/sops-nix) to manage passwords.

User passwords can be defined declaratively by specifying a hashed password in the system configuration. To generate a password hash, run the following command and enter the desired password when prompted: `mkpasswd`

The resulting hash can then be assigned to [`hashedPassword, initialHashedPassword, or hashedPasswordFile`](https://search.nixos.org/options?show=users.users.*.*hashedPassword) options within the user definition. Example:

`/etc/nixos/configuration.nix`
```nix
  users.users.alice = {
    ...
    hashedPassword = "$y$j9T$VQsJBEktGmRh14iCMzZ4v1$oN/Gb8KkSOvial2QaECWu1Oo/voyJCOZdX1nXAyGlt6";
  };
```

## User Home Directories

By default, user home directories are created at `/home/<username>` when [`users.users.<name>.isNormalUser`](https://search.nixos.org/options?show=users.users.*.isNormalUser) is true.

Custom home directories can be set via the `home` option: `users.users.alice.home = "/data/alice";`

## User Shell Configuration

*Main article: [Command Shell](Command_Shell.md)*

Login shells can be customized by setting the [`users.users.<name>.shell`](https://search.nixos.org/options?show=users.users.*.shell) option.

## User SSH Authorized Keys

*Main article: [SSH public key authentication#SSH server configuration](SSH_public_key_authentication.md#ssh-server-configuration)*

SSH authentication can be customized by setting the [`users.users.<name>.openssh.authorizedKeys`](https://search.nixos.org/options?show=users.users.*.openssh.authorizedKeys) option.

## Adding User to a group

Users can be added to a group by setting the [`users.users.<name>.extraGroups`](https://search.nixos.org/options?show=users.users.*.extraGroups) option. For example:

`/etc/nixos/configuration.nix`
```nix
  users.users.alice = {
    ...
    extraGroups = [ "wheel" "networkmanager" ];
  };
```

## Home Manager

For additional user environment configuration, including management of dotfiles, shell settings, and user-specific packages, consider using [Home Manager](Home_Manager.md).
