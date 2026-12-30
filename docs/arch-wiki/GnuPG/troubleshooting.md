---
title: "GnuPG: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#Troubleshooting"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: Troubleshooting

## su

When using `pinentry`, you must have the proper permissions of the terminal device (e.g. `/dev/tty1`) in use. However, with *su* (or *sudo*), the ownership stays with the original user, not the new one. This means that pinentry will fail with a `Permission denied` error, even as root. If this happens when attempting to use ssh, an error like `sign_and_send_pubkey: signing failed: agent refused operation` will be returned. The fix is to change the permissions of the device at some point before the use of pinentry (i.e. using gpg with an agent). If doing gpg as root, simply change the ownership to root right before using gpg:

```
# chown root $(tty)
```

and then change it back after *su* (or *sudo*) terminated.

> **Note:** The owner of tty *must* match with the user for which pinentry is running. Being part of the group `tty` **is not** enough.

> **Tip:** If you run gpg with `script` it will use a new tty with the correct ownership:
> ```
> # script -q -c "gpg --gen-key" /dev/null
> ```

## Agent complains end of file

If the pinentry program is `/usr/bin/pinentry-gnome3`, it needs a DBus session bus to run properly. See [General troubleshooting#Session permissions](../General_troubleshooting.md#session-permissions) for details.

Alternatively, you can use a variety of different options described in [#pinentry](gpg-agent.md#pinentry).

## KGpg configuration permissions

There have been issues with [kgpg](https://archlinux.org/packages/?name=kgpg) being able to access the `~/.gnupg/` options. One issue might be a result of a deprecated *options* file, see the [bug](https://bugs.kde.org/show_bug.cgi?id=290221) report.

## GNOME on Wayland overrides SSH agent socket

For Wayland sessions, `gnome-session` sets `SSH_AUTH_SOCK` to the standard gnome-keyring socket, `$XDG_RUNTIME_DIR/keyring/ssh`. This overrides any value set elsewhere.

See [GNOME/Keyring#Disabling](../GNOME/Keyring.md#disabling) on how to disable this behavior.

## mutt

Mutt might not use *gpg-agent* correctly, you need to set an [environment variable](../Environment_variables.md) `GPG_AGENT_INFO` (the content does not matter) when running mutt. Be also sure to enable password caching correctly, see [#Cache passwords](gpg-agent.md#cache-passwords).

See [this forum thread](https://bbs.archlinux.org/viewtopic.php?pid=1490821#p1490821).

## "Lost" keys, upgrading to gnupg version 2.1

When `gpg --list-keys` fails to show keys that used to be there, and applications complain about missing or invalid keys, some keys may not have been migrated to the new format.

Please read [GnuPG invalid packet workaround](https://web.archive.org/web/20160502052025/http://jo-ke.name/wp/?p=111). Basically, it says that there is a bug with keys in the old `pubring.gpg` and `secring.gpg` files, which have now been superseded by the new `pubring.kbx` file and the `private-keys-v1.d/` subdirectory and files. Your missing keys can be recovered with the following commands:

```
$ cd
$ cp -r .gnupg gnupgOLD
$ gpg --export-ownertrust > otrust.txt
$ gpg --import .gnupg/pubring.gpg
$ gpg --import-ownertrust otrust.txt
$ gpg --list-keys
```

## gpg hanged for all keyservers (when trying to receive keys)

If gpg hanged with a certain keyserver when trying to receive keys, you might need to kill dirmngr in order to get access to other keyservers which are actually working, otherwise it might keeping hanging for all of them.

## Smartcard not detected

Your user might not have the permission to access the smartcard which results in a `card error` to be thrown, even though the card is correctly set up and inserted.

One possible solution is to add a new group `scard` including the users who need access to the smartcard.

Then use [udev rules](../Udev.md), similar to the following:

`/etc/udev/rules.d/71-gnupg-ccid.rules`
```
ACTION=="add", SUBSYSTEM=="usb", ENV{ID_VENDOR_ID}=="1050", ENV{ID_MODEL_ID}=="0116|0111", MODE="660", GROUP="scard"
```

One needs to adapt VENDOR and MODEL according to the `lsusb` output, the above example is for a YubikeyNEO.

## server 'gpg-agent' is older than us (x \< y)

This warning appears if `gnupg` is upgraded and the old gpg-agent is still running. [Restart](../Help/Reading.md#control-of-systemd-units) the *user'*s `gpg-agent.socket` (i.e., use the `--user` flag when restarting).

## IPC connect call failed

Make sure `gpg-agent` and `dirmngr` are not running with `killall gpg-agent dirmngr` and the `$GNUPGHOME/crls.d/` folder has permission set to `700`.

By default, the [gnupg](https://archlinux.org/packages/?name=gnupg) package uses the directory `/run/user/$UID/gnupg/` for sockets. [GnuPG documentation](https://github.com/gpg/gnupg/blob/25ae80b8eb6e9011049d76440ad7d250c1d02f7c/README#L121-L122) states this is the preferred directory (not all file systems are supported for sockets). Validate that your `agent-socket` configuration specifies a path that has an appropriate file system. You can find your path settings for `agent-socket` by running `gpgconf --list-dirs agent-socket`.

Test that `gpg-agent` starts successfully with `gpg-agent --daemon`.

## Mitigating Poisoned PGP Certificates

In June 2019, an unknown attacker spammed several high-profile PGP certificates with tens of thousands (or hundreds of thousands) of signatures (CVE-2019-13050) and uploaded these signatures to keyservers. The existence of these poisoned certificates in a keyring causes gpg to hang with the following message:

```
gpg: removing stale lockfile (created by 7055)
```

Possible mitigation involves removing the poisoned certificate as per this [blog post](https://tech.michaelaltfield.net/2019/07/14/mitigating-poisoned-pgp-certificates/).

## Invalid IPC response and Inappropriate ioctl for device

The default pinentry program is `/usr/bin/pinentry-gtk-2`. If [gtk2](https://aur.archlinux.org/packages/gtk2/) (AUR) is unavailable, pinentry falls back to `/usr/bin/pinentry-curses` and causes signing to fail:

```
gpg: signing failed: Inappropriate ioctl for device
gpg: [stdin]: clear-sign failed: Inappropriate ioctl for device
```

You need to set the `GPG_TTY` environment variable for the pinentry programs `/usr/bin/pinentry-tty` and `/usr/bin/pinentry-curses`.

```
$ export GPG_TTY=$(tty)
```

## Keyblock resource does not exist

If you get an error like this when trying to import keys

```
gpg: keyblock resource 'gnupg_home/pubring.kbx': No such file or directory
```

it is because GnuPG will not create its home directory if it does not yet exist. Simply create it manually

```
$ mkdir -m 700 gnupg_home
```

## Subkey is created with Restricted capability

In some cases creating a subkey with a custom set of capabilities results in the subkey marked as "Restricted". This happens in the `addkey` command with option 7 or 8 ("set your own capabilities") when the capabilities are toggled in the interactive prompt. A workaround is to enter the desired capability set directly as a string instead of toggling individual capabilities, when prompted with the capability selection. For example, enter "=A" to create a subkey with only the Authentication capability.
