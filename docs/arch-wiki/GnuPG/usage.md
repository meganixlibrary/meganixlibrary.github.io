---
title: "GnuPG: Usage"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GnuPG#Usage"
license: "GFDL-1.3-or-later"
aliases: ["GPG", "Gpg"]
categories: ["Encryption", "OpenPGP", "Email", "GNU"]
revision: 879951
updated: "2026-06-23"
part_of: "GnuPG.md"
---

# GnuPG: Usage

> **Note:**
> - Whenever a *`user-id`* is required in a command, it can be specified with your key ID, fingerprint, a part of your name or email address, etc. GnuPG is flexible on this.
> - Whenever a `key-id` is needed, it can be found adding the `--keyid-format=long` flag to the command. To show the master secret key for example, run `gpg --list-secret-keys --keyid-format=long user-id`, the *key-id* is the hexadecimal hash provided on the same line as *sec*.

## Create a key pair

Generate a key pair by typing in a terminal:

```
$ gpg --full-gen-key
```

> **Warning:** When using `--full-gen-key` the generated key will advertise an AEAD mechanism, which is not understood by other [OpenPGP](../OpenPGP.md) implementations. To disable this after key creation see [#Disable unsupported AEAD mechanism](openpgp-compatibility.md#disable-unsupported-aead-mechanism).

Also add the `--expert` option to the command line to access more ciphers and in particular some newer [elliptic curves](https://en.wikipedia.org/wiki/Elliptic-curve_cryptography) like [Curve448](https://en.wikipedia.org/wiki/Curve448).

The command will prompt for answers to several questions. For general use most people will want:

- The default *ECC (sign and encrypt)* for signing and encryption keys.
- The default *Curve 25519* to use [Curve25519](https://en.wikipedia.org/wiki/Curve25519) and [Ed25519](https://en.wikipedia.org/wiki/Ed25519).
- An expiration date: a period of one year is good enough for the average user. This way even if access is lost to the keyring, it will allow others to know that it is no longer valid. At a later stage, if necessary, the expiration date can be extended without having to re-issue a new key.
- Your name and email address. You can add multiple identities to the same key later (*e.g.*, if you have multiple email addresses you want to associate with this key).
- *no* optional comment. Since the semantics of the comment field are [not well-defined](https://lists.gnupg.org/pipermail/gnupg-devel/2015-July/030150.html), it has limited value for identification.
- A secure passphrase, find some guidelines in [Security#Choosing secure passwords](../Security/passwords.md#choosing-secure-passwords).

> **Note:** The name and email address you enter here will be seen by anybody who imports your key.

> **Tip:** The simpler `--gen-key` option uses default parameters for the key cipher, size and expiry and only asks for *real name* and *email address*.

## List keys

To list keys in your public key ring:

```
$ gpg --list-keys
```

To list keys in your secret key ring:

```
$ gpg --list-secret-keys
```

## Export your public key

GnuPG's main usage is to ensure confidentiality of exchanged messages via public-key cryptography. With it each user distributes the public key of their keyring, which can be used by others to encrypt messages to the user. The private key must *always* be kept private, otherwise confidentiality is broken. See [Wikipedia:Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography) for examples about the message exchange.

So, in order for others to send encrypted messages to you, they need your public key.

To generate an ASCII version of a user's public key to file `public-key.asc` (e.g. to distribute it by e-mail):

```
$ gpg --export --armor --output public-key.asc user-id
```

Alternatively, or in addition, you can [use a keyserver](usage.md#use-a-keyserver) to share your key.

> **Tip:**
> - Add `--no-emit-version` to avoid printing the version number, or add the corresponding setting to your `gpg.conf`.
> - You can omit the `user-id` to export all public keys within your keyring. This is useful if you want to share multiple identities at once, or for importing in another application, e.g. [Thunderbird](../Thunderbird.md#use-openpgp-with-external-gnupg).

## Import a public key

In order to encrypt messages to others, as well as verify their signatures, you need their public key. To import a public key with file name `public-key.asc` to your public key ring:

```
$ gpg --import public-key.asc
```

Alternatively, try retrieving their public key [via WKD](usage.md#web-key-directory) (in case the domain of their email address supports it) or [using a keyserver](usage.md#use-a-keyserver).

If you wish to import a key ID to install a specific Arch Linux package, see [pacman/Package signing#Managing the keyring](https://wiki.archlinux.org/title/Pacman/Package_signing#Managing_the_keyring) and [Makepkg#Signature checking](https://wiki.archlinux.org/title/Makepkg#Signature_checking).

## Use a keyserver

### Sending keys

You can register your key with a public PGP key server, so that others can retrieve it without having to contact you directly:

```
$ gpg --send-keys key-id
```

> **Warning:** There are keyservers where submitted keys cannot be deleted. Some of the reasons are explained in the [MIT PGP Public Key Server FAQ](https://pgp.mit.edu/faq.html).

> **Note:** The associated email address, once published publicly, could be the target of spammers and in this case anti-spam filtering may be necessary.

### Searching and receiving keys

To find out details of a key on the keyserver, without importing it, do:

```
$ gpg --search-keys user-id
```

To import a key from a key server:

```
$ gpg --receive-keys key-id
```

To refresh/update the keychain with the latest version from a key server:

```
$ gpg --refresh-keys
```

> **Warning:**
> - You should verify the authenticity of the retrieved public key by comparing its fingerprint with one that the owner published on an independent source(s) (e.g., contacting the person directly). See [Wikipedia:Public key fingerprint](https://en.wikipedia.org/wiki/Public_key_fingerprint) for more information.
> - It is recommended to use the long key ID or the full fingerprint when receiving a key. Using a short ID may encounter collisions. All keys will be imported that have the short ID, see [fake keys found in the wild](https://lore.kernel.org/lkml/20160815153401.9EC2BADC2C@smtp.postman.i2p/) for such example.

> **Tip:** Adding `auto-key-retrieve` to the [GPG configuration file](configuration.md#configuration-files) will automatically fetch keys from the key server as needed. This is not a compromise on security, but it can be considered a **privacy violation**; see "web bug" in [gpg(1) § auto-key-retrieve](https://man.archlinux.org/man/gpg.1#auto-key-retrieve).

### Key servers

See [OpenPGP#Keyserver](../OpenPGP.md#keyserver) for a general overview of OpenPGP keyservers and their features.

An alternative key server can be specified with the `keyserver` option in one of the [configuration files](configuration.md#configuration-files), for instance:

`~/.gnupg/dirmngr.conf`
```
keyserver hkp://keyserver.ubuntu.com
```

A temporary use of another server is handy when the regular one does not work as it should. It can be achieved by, for example,

```
$ gpg --keyserver hkps://keys.openpgp.org/ --search-keys user-id
```

> **Tip:**
> - If you are experiencing keyserver failures, you may want to check your [DNS](../Domain_name_resolution.md) and your resolver configurations or its logs beforehand (e.g [systemd-resolved](../Systemd-resolved.md#dns)).
> - If receiving fails with the message `gpg: keyserver receive failed: Connection refused`, try using a different DNS server.
> - If connecting to a keyserver fails with `gpg: keyserver receive failed: Server indicated a failure`, you may need to configure gpg to use an alternate port. For example, to use port 80 on Ubuntu's keyserver, use `keyserver hkp://keyserver.ubuntu.com:80`.
> - You can connect to the keyserver over [Tor](../Tor.md) with [Tor#Torsocks](../Tor.md#torsocks). Or using the `--use-tor` command line option. See [\[4\]](https://gnupg.org/blog/20151224-gnupg-in-november-and-december.html) for more information.
> - You can connect to a keyserver using a proxy by setting the `http_proxy` [environment variable](../Environment_variables.md) and setting `honor-http-proxy` in `dirmngr.conf`. Alternatively, set `http-proxy host[:port]` in the configuration file to override the environment variable of the same name. [Restart](../Help/Reading.md#control-of-systemd-units) the `dirmngr.service` [user service](../Systemd/User.md) for the changes to take effect.

## Web Key Directory

See [OpenPGP#Web Key Directory](../OpenPGP.md#web-key-directory) for a general overview.

### Lookup certificates using WKD

When encrypting to an email address (e.g. `user@example.org`), if it is not already in the local keyring, GnuPG, by default, will retrieve the public OpenPGP key using the Web Key Directory protocol (i.e. GnuPG will download the key via HTTPS from the `example.org` web server). For example:

```
$ gpg --recipient user@example.org --encrypt doc
```

To retrieve a public key and import it into your keyring, use the `--locate-keys` or `--locate-external-keys` options. The former will not do anything if the key already exists in the local keyring, while the later will always refresh the key. For example:

```
$ gpg --locate-external-keys user@example.org
```

> **Note:** GnuPG's automatic key retrieval is controlled with the `--auto-key-locate` option which defaults to `local,wkd`; see its description in [gpg(1)](https://man.archlinux.org/man/gpg.1). In case you have set `auto-key-locate` to a value without `wkd` in the [GPG configuration file](configuration.md#configuration-files), you can use the `--auto-key-locate clear,wkd` command line option to override it.

### Create a WKD

If you control the domain of your email address yourself and have a web server that provides HTTPS with a trusted TLS certificate, you can follow [this guide](https://wiki.gnupg.org/WKDHosting) to enable WKD for your domain.

## Encrypt and decrypt

### Asymmetric

You need to [import a public key](usage.md#import-a-public-key) of a user before encrypting (option `-e`/`--encrypt`) a file or message to that recipient (option `-r`/`--recipient`). Additionally you need to [create a key pair](usage.md#create-a-key-pair) if you have not already done so.

To encrypt a file with the name *doc*, use:

```
$ gpg --recipient user-id --encrypt doc
```

To decrypt (option `-d`/`--decrypt`) a file with the name *doc*.gpg encrypted with your public key, use:

```
$ gpg --output doc --decrypt doc.gpg
```

*gpg* will prompt you for your passphrase and then decrypt and write the data from *doc*.gpg to *doc*. If you omit the `-o`/`--output` option, *gpg* will write the decrypted data to stdout.

> **Tip:**
> - Add `--armor` to encrypt a file using ASCII armor, suitable for copying and pasting a message in text format.
> - Use `-R user-id` or `--hidden-recipient user-id` instead of `-r` to not put the recipient key IDs in the encrypted message. This helps to hide the receivers of the message and is a limited countermeasure against traffic analysis.
> - Add `--no-emit-version` to avoid printing the version number, or add the corresponding setting to your configuration file.
> - You can use GnuPG to encrypt your sensitive documents by using your own user-id as recipient or by using the `--default-recipient-self` flag; however, you can only do this one file at a time, although you can always tarball various files and then encrypt the tarball. See also [Data-at-rest encryption#Available methods](../Data-at-rest_encryption.md#available-methods) if you want to encrypt directories or a whole file-system.

### Symmetric

Symmetric encryption does not require the generation of a key pair and can be used to simply encrypt data with a passphrase. Simply use `-c`/`--symmetric` to perform symmetric encryption:

```
$ gpg -c doc
```

The following example:

- Encrypts `doc` with a symmetric cipher using a passphrase
- Uses the AES-256 cipher algorithm to encrypt the data
- Uses the SHA-512 digest algorithm to mangle the passphrase and generate the encryption key
- Mangles the passphrase for 65536 iterations

```
$ gpg -c --s2k-cipher-algo AES256 --s2k-digest-algo SHA512 --s2k-count 65536 doc
```

To decrypt a symmetrically encrypted `doc.gpg` using a passphrase and output decrypted contents into the same directory as `doc` do:

```
$ gpg --output doc --decrypt doc.gpg
```

### Directory

Encrypting/decrypting a directory can be done with [gpgtar(1)](https://man.archlinux.org/man/gpgtar.1).

Encrypt:

```
$ gpgtar -c -o dir.gpg dir
```

Decrypt:

```
$ gpgtar -d dir.gpg
```
