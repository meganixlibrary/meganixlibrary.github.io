---
title: "GnuPG: Smartcards"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#Smartcards"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: Smartcards

> **This article or section needs expansion.** **Reason:** GnuPG 2.3+ has a [gpg-card(1)](https://man.archlinux.org/man/gpg-card.1) tool. (Discuss in [Talk:GnuPG](https://wiki.archlinux.org/title/Talk:GnuPG))

GnuPG uses *scdaemon* as an interface to your smartcard reader, please refer to the [man page](../Man_page.md) [scdaemon(1)](https://man.archlinux.org/man/scdaemon.1) for details.

GnuPG's *gpg-card* tool can be used to configure *scdaemon* and serves as front-end for smartcard configuration, see [gpg-card(1)](https://man.archlinux.org/man/gpg-card.1) for details.

> **Warning:** GnuPG 2.4.3 (and 2.2.42, 2.4.2 not packaged by Arch Linux) contained a security regression that may have retained a clear private key backup, if you used it to move a key to a smartcard with the `gpg --edit-card` command.[\[13\]](https://dev.gnupg.org/T6944) See the [GnuPG advisory](https://gnupg.org/blog/20240125-smartcard-backup-key.html) for information and remediation with `gpg-card checkkeys`.

## GnuPG only setups

> **Note:** To allow scdaemon direct access to USB smartcard readers the optional dependency [libusb-compat](https://archlinux.org/packages/?name=libusb-compat) must be installed

If you do not plan to use other cards but those based on GnuPG, you should check the `reader-port` parameter in `~/.gnupg/scdaemon.conf`. The value '0' refers to the first available serial port reader and a value of '32768' (default) refers to the first USB reader.

## GnuPG with pcscd (PCSC Lite)

[pcscd(8)](https://man.archlinux.org/man/pcscd.8) is a daemon which handles access to smartcard (SCard API). In earlier versions, if GnuPG's scdaemon failed to connect to the smartcard directly (e.g. by using its integrated CCID support), it fell back and tried to find a smartcard using the PCSC Lite driver. [Since version 2.4](https://dev.gnupg.org/rG6b93b92111cb8ce6d06c6f71bd62cfb314663b8c) however, you will have to add the `disable-ccid` option in `~/.gnupg/scdaemon.conf`, to be able to use pcscd.

To use pscsd [install](../Help/Reading.md#installation-of-packages) [pcsclite](https://archlinux.org/packages/?name=pcsclite) and [ccid](https://archlinux.org/packages/?name=ccid). Then [start](../Help/Reading.md#control-of-systemd-units) and/or [enable](../Help/Reading.md#control-of-systemd-units) `pcscd.service`. Alternatively start and/or enable `pcscd.socket` to activate the daemon when needed.

### Always use pcscd

If you are using any smartcard with an opensc driver (e.g.: ID cards from some countries) you should pay some attention to GnuPG configuration. Out of the box you might receive a message like this when using `gpg --card-status`

```
gpg: selecting openpgp failed: ec=6.108
```

By default, scdaemon will try to connect directly to the device. This connection will fail if the reader is being used by another process. For example: the pcscd daemon used by OpenSC. To cope with this situation we should use the same underlying driver as opensc so they can work well together. In order to point scdaemon to use pcscd you should remove `reader-port` from `~/.gnupg/scdaemon.conf`, specify the location to `libpcsclite.so` library and disable ccid so we make sure that we use pcscd:

`~/.gnupg/scdaemon.conf`
```
pcsc-driver /usr/lib/libpcsclite.so
card-timeout 5
disable-ccid
```

Please check [scdaemon(1)](https://man.archlinux.org/man/scdaemon.1) if you do not use OpenSC.

### Shared access with pcscd

GnuPG `scdaemon` is the only popular `pcscd` client that uses `PCSC_SHARE_EXCLUSIVE` flag when connecting to `pcscd`. Other clients like OpenSC PKCS#11 that are used by browsers and programs listed in [Electronic identification](../Electronic_identification.md) are using `PCSC_SHARE_SHARED` that allows simultaneous access to single smartcard. `pcscd` will not give exclusive access to smartcard while there are other clients connected. This means that to use GnuPG smartcard features you must before have to close all your open browser windows or do some other inconvenient operations.

Starting from version 2.2.28 LTS and 2.3.0 you can enable shared access by modifying your `scdaemon.conf` file and adding the line `pcsc-shared` to the end of it. Keep in mind that [scdaemon(1) § --pcsc-shared](https://man.archlinux.org/man/scdaemon.1#pcsc) describes this flag as a "somewhat dangerous option" due to "certain information being cached from the card".

#### Multi applet smart cards

When using [YubiKeys](../YubiKey.md) or other multi applet USB dongles with OpenSC PKCS#11 may run into problems where OpenSC switches your Yubikey from OpenPGP to PIV applet, breaking the `scdaemon`.

You can hack around the problem by forcing OpenSC to also use the OpenPGP applet. Open `/etc/opensc.conf` file, search for Yubikey and change the `driver = "PIV-II";` line to `driver = "openpgp";`. If there is no such entry, use `opensc-tool --atr` provided by [opensc](https://archlinux.org/packages/?name=opensc). Search for the Answer to Reset `ATR: 12 34 56 78 90 AB CD ...`. Then create a new `card_atr` block referencing your device ATR within the `app` block.

`/etc/opensc.conf`
```
app default {
    ...
    card_atr 12:23:34:45:67:89:ab:cd:... {
        name = "YubiKey Neo";
        driver = "openpgp"
    }
}
...
```

After that you can test with `pkcs11-tool -O --login` that the OpenPGP applet is selected by default. Other PKCS#11 clients like browsers may need to be restarted for that change to be applied.

### Using a smart card on a remote client

If for example you log into a machine via SSH or share a smart card to [WSL](https://wiki.archlinux.org/title/Install_Arch_Linux_on_WSL) via [usbipd-win](https://github.com/dorssel/usbipd-win) and try to use an attached device via pcscd, you will notice errors such as:

```
gpg: selecting card failed: No such device
gpg: OpenPGP card not available: No such device
```

This is due to [Polkit](../Polkit.md) restricting access to local clients. To fix this, you can add a rule to allow certain users in all cases. The below rule allows all users in the `wheel` group to access devices via `pcscd`:

`/etc/polkit-1/rules.d/99-pcscd.rules`
```
polkit.addRule(function(action, subject) {
    if (action.id == "org.debian.pcsc-lite.access_card" &&
        subject.isInGroup("wheel")) {
        return polkit.Result.YES;
    }
});
polkit.addRule(function(action, subject) {
    if (action.id == "org.debian.pcsc-lite.access_pcsc" &&
        subject.isInGroup("wheel")) {
        return polkit.Result.YES;
    }
});
```

After creating the file, make sure to [restart](../Help/Reading.md#control-of-systemd-units) `polkit.service`.
