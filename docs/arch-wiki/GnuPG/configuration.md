---
title: "GnuPG: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#Configuration"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: Configuration

## Home directory

The GnuPG home directory is where the GnuPG suite stores its keyrings and private keys, and reads configurations from. By default, the path used is `~/.gnupg`. There are two ways to override this:

- Set the `$GNUPGHOME` [environment variable](../Environment_variables.md).
- Use the `--homedir` argument, e.g. `$ gpg --homedir path/to/dir` [\[1\]](https://www.gnupg.org/documentation/manuals/gnupg/GPG-Configuration-Options.html).

By default, the home directory has its [permissions](../File_permissions_and_attributes.md) set to `700` and the files it contains have their permissions set to `600`. Only the owner of the directory has permission to read, write, and access the files. This is for security purposes and should not be changed. In case this directory or any file inside it does not follow this security measure, you will get warnings about unsafe file and home directory permissions.

## Configuration files

All of GnuPG's behavior is configurable via command line arguments. For arguments you would like to be the default, you can add them to the respective configuration file:

- *gpg* checks `gnupg_home/gpg.conf` (user) and `/etc/gnupg/gpg.conf` (global) [\[2\]](https://dev.gnupg.org/T4788). Since *gpg* is the main entrypoint for GnuPG, most configuration of interest will be here. See [GPG Options](https://www.gnupg.org/documentation/manuals/gnupg/GPG-Options.html) for possible options.
- *dirmngr* checks `gnupg_home/dirmngr.conf` and `/etc/gnupg/dirmngr.conf`. *dirmngr* is a program internally invoked by `gpg` to access PGP keyservers [\[3\]](https://www.gnupg.org/documentation/manuals/gnupg/Invoking-DIRMNGR.html). See [Dirmngr Options](https://www.gnupg.org/documentation/manuals/gnupg/Dirmngr-Options.html) for possible options.

These two configuration files cover the common usecases, but there are more auxiliary programs in the GnuPG suite with their own options. See the [GnuPG manual](https://www.gnupg.org/documentation/manuals/gnupg/index.html) for a comprehensive list.

Create the desired file(s), and set their permissions to `600` as discussed in [#Home directory](configuration.md#home-directory).

Add to these files any long options you want. Do not write the two dashes, but simply the name of the option and required arguments. For example, to make GnuPG always use a keyring at a specific path, as if it was invoked as `gpg --no-default-keyring --keyring keyring-path ...`:

`gnupg_home/gpg.conf (or /etc/gnupg/gpg.conf)`
```
no-default-keyring
keyring keyring-path
```

Other examples are found in [#See also](see-also.md).

Additionally, [pacman](https://wiki.archlinux.org/title/Pacman) uses a different set of configuration files for package signature verification. See [Pacman/Package signing](https://wiki.archlinux.org/title/Pacman/Package_signing) for details.

## Default options for new users

If you want to setup some default options for new users, put configuration files in `/etc/skel/.gnupg/`. When the new user is added in system, files from here will be copied to its GnuPG home directory. There is also a simple script called *addgnupghome* which you can use to create new GnuPG home directories for existing users:

```
# addgnupghome user1 user2
```

This will add the respective `/home/user1/.gnupg/` and `/home/user2/.gnupg/` and copy the files from the skeleton directory to it. Users with existing GnuPG home directory are simply skipped.
