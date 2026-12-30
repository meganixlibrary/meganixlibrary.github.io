---
title: "JSON User Records: Fields in the secret section"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#fields-in-the-secret-section"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: Fields in the secret section

As mentioned, the `secret` section of the user record should never be persisted nor transferred across machines. It is only defined in short-lived operations, for example when a user record is first created or registered, as the secret key data needs to be available to derive encryption keys from and similar.

The `secret` field of the top-level user record contains the following fields:

`password` → an array of strings, each containing a plain text password.

`tokenPin` → an array of strings, each containing a plain text PIN, suitable for unlocking security tokens that require that. (The field `pkcs11Pin` should be considered a compatibility alias for this field, and merged with `tokenPin` in case both are set.)

`pkcs11ProtectedAuthenticationPathPermitted` → a boolean. If set to true allows the receiver to use the PKCS#11 "protected authentication path" (i.e. a physical button/touch element on the security token) for authenticating the user. If false or unset, authentication this way shall not be attempted.

`fido2UserPresencePermitted` → a boolean. If set to true allows the receiver to use the FIDO2 "user presence" flag. This is similar to the concept of `pkcs11ProtectedAuthenticationPathPermitted`, but exposes the FIDO2 "up" concept behind it. If false or unset authentication this way shall not be attempted.

`fido2UserVerificationPermitted` → a boolean. If set to true allows the receiver to use the FIDO2 "user verification" flag. This is similar to the concept of `pkcs11ProtectedAuthenticationPathPermitted`, but exposes the FIDO2 "uv" concept behind it. If false or unset authentication this way shall not be attempted.
