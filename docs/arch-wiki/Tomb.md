---
title: "Tomb"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Tomb"
license: "GFDL-1.3-or-later"
categories: ["Data-at-rest encryption"]
revision: 872360
updated: "2026-04-27"
---

# Tomb

**Related articles**

- [Data-at-rest encryption](Data-at-rest_encryption.md)
- [dm-crypt](Dm-crypt.md)
- [TrueCrypt](VeraCrypt.md)
- [Tcplay](Tcplay.md)

From [the official website](https://www.dyne.org/software/tomb/):

Tomb is 100% free and open source software to make strong encryption easy to use.

A tomb is like a locked folder that can be safely transported and hidden in a filesystem.

Keys can be kept separate: for instance the tomb on your computer and the key on a USB stick.

Tomb aims to be a really simple to use software to manage "encrypted directories", called tombs. A tomb can only be opened if you both have a keyfile and you know the password.

## Installation

[Install](Help/Reading.md#installation-of-packages) [tomb](https://aur.archlinux.org/packages/tomb/) (AUR) or [tomb-git](https://aur.archlinux.org/packages/tomb-git/) (AUR).

## Usage

Tomb is meant to be used from the console as a single, non-interactive script. it also provides **tomb-open**, which is a simple interactive script to help you create a tomb, open it, retrieve keys from USB.

Tombs are operated from a terminal command line and require root access to the machine (or just [sudo](Sudo.md) access to the script).

To create a 100 MiB tomb called "secret" do:

```
# tomb dig -s 100 secret.tomb
# tomb forge secret.tomb.key
# tomb lock secret.tomb -k secret.tomb.key
```

To open it, do:

```
# tomb open secret.tomb -k secret.tomb.key
```

And after you are done:

```
# tomb close
```

For more information see `tomb -h` and `man tomb`.

> **This article or section needs expansion.** **Reason:** Tomb added support for [FIDO2 passkeys](https://github.com/dyne/tomb/blob/master/doc/FIDO2.md) [\[1\]](https://github.com/dyne/tomb/blob/master/tomb#L759-L762) [\[2\]](https://github.com/dyne/tomb/commit/4ce863edf66c9b41d4ec6199a8245a6aaabfa757) (Discuss in [Talk:Tomb](https://wiki.archlinux.org/title/Talk:Tomb))

## Advanced features

The [advanced features](https://github.com/dyne/Tomb/wiki/Advancedfeatures) are:

- [steganography](https://en.wikipedia.org/wiki/steganography) to hide the key inside a jpeg/wav file.
  - This feature can be used on its own using [steghide](https://aur.archlinux.org/packages/steghide/) (AUR).
  - If an attacker assumes you are using this feature (i.e., [searching](https://wiki.archlinux.org/title/Pacman#Querying_package_databases) for [steghide](https://aur.archlinux.org/packages/steghide/) (AUR)) they can scan your system using [stegseek](https://aur.archlinux.org/packages/stegseek/) (AUR).
- bind hooks: can automatically apply a `mount` to a subdirectory inside a tomb with the `--bind` operation to one outside. Suppose, for example, you would like to encrypt your `Documents` directory. Then you can create a tomb which contains it (and others too, if you want) and create a simple configuration file inside the tomb itself. When you run `tomb open` it will automatically bind the directories into the right places. This way you will easily get an encrypted documents folder, browser profile, or maildir.
- post hooks: commands that are run when the tomb is opened, or closed. You can imagine lot of things for this: open files inside the tomb, put your computer in a "paranoid" status (for example, disabling swap), etc.

## See also

- [manpage (available as pdf also)](https://github.com/dyne/Tomb/blob/master/doc/tomb.1)
- [home page](https://www.dyne.org/software/tomb/)
- [quickstart](https://github.com/dyne/Tomb/wiki/Quickstart)
