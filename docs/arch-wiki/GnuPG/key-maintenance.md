---
title: "GnuPG: Key maintenance"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#Key_maintenance"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: Key maintenance

## Backup your private key

To backup your private key do the following:

```
$ gpg --export-secret-keys --armor --output private-key.asc user-id
```

If the private key is protected by a passphrase, the exported key file will be protected by the same one.

GnuPG may ask you to enter the passphrase for the key. This is required, because the internal protection method of the secret key is different from the one specified by the OpenPGP protocol.[\[5\]](https://www.gnupg.org/documentation/manuals/gnupg/Operational-GPG-Commands.html)

> **Warning:**
> - The passphrase is usually the weakest link in protecting your secret key. Place the private key in a safe place on a different system/device, such as a locked container or encrypted drive. It is the only safety you have to regain control to your keyring in case of, for example, a drive failure, theft or worse.
> - This method of backing up key has some security limitations. See the [Moving GPG Keys Privately](https://vhs.codeberg.page/post/moving-gpg-keys-privately/) post on VHSblog for a potentially more secure way to back up and import keys using *gpg*.

To import the backup of your private key:

```
$ gpg --import private-key.asc
```

> **Tip:** [Paperkey](../Paperkey.md) can be used to export private keys as human readable text or machine readable barcodes that can be printed on paper and archived.

## Backup your revocation certificate

Revocation certificates are automatically generated for newly generated keys. These are by default located in `~/.gnupg/openpgp-revocs.d/`. The filename of the certificate is the fingerprint of the key it will revoke. The revocation certificates can also be generated manually by the user later using:

```
$ gpg --gen-revoke --armor --output revcert.asc user-id
```

This certificate can be used to [revoke a key](key-maintenance.md#revoke-a-key) if it is ever lost or compromised. The backup will be useful if you have no longer access to the secret key and are therefore not able to generate a new revocation certificate with the above command. It is short enough to be printed out and typed in by hand if necessary.

> **Warning:** Anyone with access to the revocation certificate can revoke the key publicly, this action cannot be undone. Protect your revocation certificate like you protect your secret key.

## Edit your key

Running the `gpg --edit-key user-id` command will present a menu which enables you to do most of your key management related tasks.

Type `help` in the edit key sub menu to show the complete list of commands. Some useful ones:

```
> passwd       # change the passphrase
> clean        # compact any user ID that is no longer usable (e.g revoked or expired)
> revkey       # revoke a key
> addkey       # add a subkey to this key
> expire       # change the key expiration time
> adduid       # add additional names, comments, and email addresses
> addphoto     # add photo to key (must be JPG, 240x288 recommended, enter full path to image when prompted)
```

> **Tip:** If you have multiple email accounts you can add each one of them as an identity, using `adduid` command. You can then set your favourite one as `primary`.

## Exporting subkey

If you plan to use the same key across multiple devices, you may want to strip out your master key and only keep the bare minimum encryption subkey on less secure systems.

First, find out which subkey you want to export.

```
$ gpg --list-secret-keys --with-subkey-fingerprint
```

Select only that subkey to export.

`$ mktemp -d`
```
/tmp/tmp.XXXXXXXXXX
```

```
$ gpg --armor --export-secret-subkeys --output /tmp/tmp.XXXXXXXXXX/subkey.asc subkey-id!
```

> **Warning:** If you forget to add the exclamation mark (`!`), all of your subkeys will be exported.

At this point you could stop, but it is most likely a good idea to change the passphrase as well. Import the key into a temporary folder.

```
$ gpg --homedir /tmp/tmp.XXXXXXXXXX --import /tmp/tmp.XXXXXXXXXX/subkey.asc
$ gpg --homedir /tmp/tmp.XXXXXXXXXX --edit-key user-id
> passwd
> save
$ gpg --homedir /tmp/tmp.XXXXXXXXXX --armor --output /tmp/tmp.XXXXXXXXXX/subkey.altpass.asc --export-secret-subkeys subkey-id!
```

> **Note:** You will get a warning that the master key was not available and the password was not changed, but that can safely be ignored as the subkey password was.

At this point, you can now use `/tmp/tmp.XXXXXXXXXX/subkey.altpass.asc` on your other devices.

## Extending expiration date

> **Warning:** **Never** delete your expired or revoked subkeys unless you have a good reason. Doing so will cause you to lose the ability to decrypt files encrypted with the old subkey. Please **only** delete expired or revoked keys from other users to clean your keyring.

It is good practice to set an expiration date on your subkeys, so that if you lose access to the key (e.g. you forget the passphrase) the key will not continue to be used indefinitely by others. When the key expires, it is relatively straight-forward to extend the expiration date:

```
$ gpg --edit-key user-id
> expire
```

You will be prompted for a new expiration date, as well as the passphrase for your secret key, which is used to sign the new expiration date.

> **Tip:** An exact expiration date and time can be specified by entering a `YYYY-MM-DD` formatted date or `YYYYMMDDThhmmss` formatted timestamp as the expiration value.

Repeat this for any further subkeys that have expired:

```
> key 1
> expire
```

Finally, save the changes and quit:

```
> save
```

Update it to a keyserver.

```
$ gpg --keyserver keyserver.ubuntu.com --send-keys key-id
```

Alternatively, if you use this key on multiple computers, you can export the public key (with new signed expiration dates) and import it on those machines:

```
$ gpg --export --output pubkey.gpg user-id
$ gpg --import pubkey.gpg
```

There is no need to re-export your secret key or update your backups: the master secret key itself never expires, and the signature of the expiration date left on the public key and subkeys is all that is needed.

## Rotating subkeys

> **Warning:** **Never** delete your expired or revoked subkeys unless you have a good reason. Doing so will cause you to lose the ability to decrypt files encrypted with the old subkey. Please **only** delete expired or revoked keys from other users to clean your keyring.

Alternatively, if you prefer to stop using subkeys entirely once they have expired, you can create new ones. Do this a few weeks in advance to allow others to update their keyring.

> **Tip:** You do not need to create a new key simply because it is expired. You can extend the expiration date, see [#Extending expiration date](key-maintenance.md#extending-expiration-date).

Create new subkey (repeat for both signing and encrypting key)

```
$ gpg --edit-key user-id
> addkey
```

And answer the following questions it asks (see [#Create a key pair](usage.md#create-a-key-pair) for suggested settings).

Save changes

```
> save
```

Update it to a keyserver.

```
$ gpg --keyserver pgp.mit.edu --send-keys user-id
```

You will also need to export a fresh copy of your secret keys for backup purposes. See [#Backup your private key](key-maintenance.md#backup-your-private-key) for details on how to do this.

> **Tip:** Revoking expired subkeys is unnecessary and arguably bad form. If you are constantly revoking keys, it may cause others to lack confidence in you.

## Revoke a key

Key revocation should be performed if the key is compromised, superseded, no longer used, or you forget your passphrase. This is done by merging the key with the revocation certificate of the key.

If you have no longer access to your keypair, first [import a public key](usage.md#import-a-public-key) to import your own key.

Then, to revoke the key, import the file saved in [#Backup your revocation certificate](key-maintenance.md#backup-your-revocation-certificate):

```
$ gpg --import revcert.asc
```

Now the revocation needs to be made public. [Use a keyserver](usage.md#use-a-keyserver) to send the revoked key to a public PGP server if you used one in the past, otherwise, export the revoked key to a file and distribute it to your communication partners.
