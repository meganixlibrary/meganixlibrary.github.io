---
title: "Initiative for Open Authentication"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Initiative_for_Open_Authentication"
license: "GFDL-1.3-or-later"
aliases: ["OATH"]
categories: ["Authentication"]
revision: 876462
updated: "2026-05-25"
---

# Initiative for Open Authentication

**Related articles**

- [U2F](Universal_2nd_Factor.md)
- [Data-at-rest encryption](Data-at-rest_encryption.md)
- [Google Authenticator](Google_Authenticator.md)
- [identity management](Identity_management.md)
- [Yubikey](YubiKey.md)
- [pam_oath](Pam_oath.md)
- [pass](Pass.md)

The [Initiative for Open Authentication](https://en.wikipedia.org/wiki/Initiative_for_Open_Authentication) (OATH) is an industry-wide collaboration to develop an open reference architecture using open standards to promote the adoption of strong authentication. They publish the standard which Google Authenticator and other common 2-factor applications use.

## Installation

The following packages can be used to generate, transfer, and validate OATH credentials:

- [oath-toolkit](https://archlinux.org/packages/?name=oath-toolkit) - Takes credentials and generates codes. Includes a PAM module for user authentication. See [pam_oath](Pam_oath.md).
- [libpam-google-authenticator](https://archlinux.org/packages/?name=libpam-google-authenticator) - Offers a client program `google-authenticator` for generating new credentials and a PAM module for user authentication. See [Google Authenticator](Google_Authenticator.md).
- [pass-otp](https://archlinux.org/packages/?name=pass-otp) - Adds OATH support to [pass](https://archlinux.org/packages/?name=pass)
- [zbar](https://archlinux.org/packages/?name=zbar) - Decodes QR codes
- [qrencode](https://archlinux.org/packages/?name=qrencode) - Encodes QR codes

> **Note:** OATH may generate invalid outputs if time sync is not active.

Some OATH methods rely on a correct time synchronization. Diagnose by `timedatectl status` and ensure `System clock synchronized: yes`. If not, configure a [Network Time Protocol](System_time.md#time-synchronization) client.

## Standards

OATH has created two standards of significance to an Arch user, both based on a Base32-encoded shared secret of arbitrary length:

- **HOTP**: HMAC (Hash-based message authentication code) One-time Password ([HOTP](https://en.wikipedia.org/wiki/HMAC-based_One-time_Password_algorithm)). Every time a password is generated, a counter is incremented. This value is concatenated with a secret key, and then hashed to generate a 6-10 digit code. The authenticating party does the same, except it increments a counter when a code is successfully authenticated. To handle desynchronization of the counter, the authenticating party can also check several (30-100) additional values beyond its current counter state.
- **TOTP**: Time-based one-time-password ([TOTP](https://en.wikipedia.org/wiki/Time-based_One-time_Password_algorithm)), which works much like HOTP except it uses the current time instead of a counter. This solves the desynchronization problem, and eliminates the possibility of an adversary recording OTPs for use later.

## URI credential format

Credentials are usually shared in a QR-encoded [URI format](https://github.com/google/google-authenticator/wiki/Key-Uri-Format). All fields must be URI-encoded strings:

```
otpauth://TYPE/LABEL?PARAMETERS
```

> **Warning:** A URI formatted credential, and any QR code generated from it, contains all information required to generate valid one-time passwords. Protect it as you would any other password.

- **TYPE**: `totp` or `hotp`
- **LABEL**: Identifies which account a key is associated with, optionally prefixed with an issuer string. Example: `Arch%20Wiki:archie@archlinux.example`
- **PARAMETERS**: Take the standard URI parameter format - `?name=value&name=value...`

- `secret` - required; this is the Base32 shared secret.
- `issuer` - Indicates the provider or service the account is associated with. If this is absent, the issuer prefix of the label will be used. If both are present, they should be equal.
- `algorithm` - `SHA1` by default. Can also be `SHA256` or `SHA512`.
- `digits` - How long passcodes should be. Default is 6, can be 8.
- `counter` - Required if using HOTP. Initial counter value.
- `period` - Optional if using TOTP. Sets how long a code is valid, 30 seconds by default.

Here is an example:

```
otpauth://totp/Example%20Company:archie@google.com?secret=JBSWY3DPEHPK3PXP&issuer=Example%20Company
         |type|  issuer prefix  |     account     |         secret        |     issuer            |
              |               label               |                  parameters                   |
```

## Tips and tricks

### Decode QR codes

This can be accomplished with tools from [zbar](https://archlinux.org/packages/?name=zbar). Decode a PNG file:

```
$ zbarimg my_qr_code.png --quiet --raw
```

Decode images from a camera:

```
$ zbarcam /dev/video0
```

Take a screenshot with [import(1)](https://man.archlinux.org/man/import.1) and decode it to the [clipboard](Clipboard.md):

```
$ import -silent -window root png:- | zbarimg --quiet --raw - | xclip -selection clipboard
```

### Create QR codes

The [qrencode](https://archlinux.org/packages/?name=qrencode) package is useful here.

Encode a URI, save it as a PNG:

```
$ qrencode -o my_code.png 'MY_URI'
```

Encode a URI, print a QR code to the terminal:

```
$ qrencode -t ansiutf8 'MY_URI'
```

Encode a URI, copy it to the [clipboard](Clipboard.md) as a PNG:

```
$ qrencode -o - 'MY_URI' | xclip -selection clipboard -t image/png
```

### Generate keys

To generate your own key in the proper format, you can use something like the following:

```
$ head -c 16 /dev/urandom | base32 --wrap 0
```

### Generate OTPs from the command line

Use [oathtool(1)](https://man.archlinux.org/man/oathtool.1) from [oath-toolkit](https://archlinux.org/packages/?name=oath-toolkit):

```
$ oathtool --base32 --totp KEY
```

Many password managers, including [pass](Pass.md) and [KeePass](KeePass.md) also offer support for generating these codes.

### Linux User authentication with PAM

See either [pam_oath](Pam_oath.md) or [Google Authenticator](Google_Authenticator.md).

## See also

- [Standard specifications](https://openauthentication.org/specifications.html)
- [URI format reference](https://github.com/google/google-authenticator/wiki/Key-Uri-Format)
- [QR and barcode decoder](https://zxing.org/w/decode.jspx) - Do not enter actual credentials here.
- [QR code tester (archive.org)](https://web.archive.org/web/20210127122609/https://rootprojects.org/authenticator/) - Do not enter actual credentials here.
