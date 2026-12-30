---
title: "homectl(1): Authentication User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Authentication%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Authentication User Record Properties

## `--ssh-authorized-keys=KEYS`

Either takes a SSH authorized key line to associate with the user record or a `@` character followed by a path to a file to read one or more such lines from. SSH keys configured this way are made available to SSH to permit access to this home directory and user record. This option may be used more than once to configure multiple SSH keys.

Added in version 245.

## `--pkcs11-token-uri=URI`

Takes an RFC 7512 PKCS#11 URI referencing a security token (e.g. YubiKey or PIV smartcard) that shall be able to unlock the user account. The security token URI should reference a security token with exactly one pair of X.509 certificate and private key. A random secret key is then generated, encrypted with the public key of the X.509 certificate, and stored as part of the user record. At login time it is decrypted with the PKCS#11 module and then used to unlock the account and associated resources. See below for an example how to set up authentication with a security token.

Instead of a valid PKCS#11 URI, the special strings `list` and `auto` may be specified. If `list` is passed, a brief table of suitable, currently plugged in PKCS#11 hardware tokens is shown, along with their URIs. If `auto` is passed, a suitable PKCS#11 hardware token is automatically selected (this operation will fail if there isn't exactly one suitable token discovered). The latter is a useful shortcut for the most common case where a single PKCS#11 hardware token is plugged in.

Note that many hardware security tokens implement both PKCS#11/PIV and FIDO2 with the `hmac-secret` extension (for example: the YubiKey 5 series), as supported with the `--fido2-device=` option below. Both mechanisms are similarly powerful, though FIDO2 is the more modern technology. PKCS#11/PIV tokens have the benefit of being recognizable before authentication and hence can be used for implying the user identity to use for logging in, which FIDO2 does not allow. PKCS#11/PIV devices generally require initialization (i.e. storing a private/public key pair on them, see example below) before they can be used; FIDO2 security tokens generally do not required that, and work out of the box.

Added in version 245.

## `--fido2-credential-algorithm=STRING`

Specify COSE algorithm used in credential generation. The default value is `es256`. Supported values are `es256`, `rs256` and `eddsa`.

`es256` denotes ECDSA over NIST P-256 with SHA-256. `rs256` denotes 2048-bit RSA with PKCS#1.5 padding and SHA-256. `eddsa` denotes EDDSA over Curve25519 with SHA-512.

Note that your authenticator may choose not to support some algorithms.

Added in version 251.

## `--fido2-device=PATH`

Takes a path to a Linux `hidraw` device (e.g. `/dev/hidraw1`), referring to a FIDO2 security token implementing the `hmac-secret` extension that shall be able to unlock the user account. A random salt value is generated on the host and passed to the FIDO2 device, which calculates a HMAC hash of the salt using an internal secret key. The result is then used as the key to unlock the user account. The random salt is included in the user record, so that whenever authentication is needed it can be passed to the FIDO2 token again.

Instead of a valid path to a FIDO2 `hidraw` device the special strings `list` and `auto` may be specified. If `list` is passed, a brief table of suitable discovered FIDO2 devices is shown. If `auto` is passed, a suitable FIDO2 token is automatically selected, if exactly one is discovered. The latter is a useful shortcut for the most common case where a single FIDO2 hardware token is plugged in.

Note that FIDO2 devices suitable for this option must implement the `hmac-secret` extension. Most current devices (such as the YubiKey 5 series) do. If the extension is not implemented the device cannot be used for unlocking home directories.

The FIDO2 device may be subsequently removed by setting the device path to an empty string (e.g. `homectl update $USER --fido2-device=""`).

Note that many hardware security tokens implement both FIDO2 and PKCS#11/PIV (and thus may be used with either `--fido2-device=` or `--pkcs11-token-uri=`), for a discussion see above.

Added in version 246.

## `--fido2-with-client-pin=BOOL`

When enrolling a FIDO2 security token, controls whether to require the user to enter a PIN when unlocking the account (the FIDO2 `clientPin` feature). Defaults to `yes`. (Note: this setting is without effect if the security token does not support the `clientPin` feature at all, or does not allow enabling or disabling it.)

Added in version 249.

## `--fido2-with-user-presence=BOOL`

When enrolling a FIDO2 security token, controls whether to require the user to verify presence (tap the token, the FIDO2 `up` feature) when unlocking the account. Defaults to `yes`. (Note: this setting is without effect if the security token does not support the `up` feature at all, or does not allow enabling or disabling it.)

Added in version 249.

## `--fido2-with-user-verification=BOOL`

When enrolling a FIDO2 security token, controls whether to require user verification when unlocking the account (the FIDO2 `uv` feature). Defaults to `no`. (Note: this setting is without effect if the security token does not support the `uv` feature at all, or does not allow enabling or disabling it.)

Added in version 249.

## `--recovery-key=BOOL`

Accepts a boolean argument. If enabled a recovery key is configured for the account. A recovery key is a computer generated access key that may be used to regain access to an account if the password has been forgotten or the authentication token lost. The key is generated and shown on screen, and should be printed or otherwise transferred to a secure location. A recovery key may be entered instead of a regular password to unlock the account.

Added in version 247.

## `--recovery-key-file=PATH`

Attempts to write the generated recovery key to the specified file. The file is created with access mode `0600` and must not exist yet. This option may only be used together with `--recovery-key=yes`. If the file cannot be written, a warning is shown and the account operation still succeeds. The recovery key is always shown on screen.

Added in version 262.
