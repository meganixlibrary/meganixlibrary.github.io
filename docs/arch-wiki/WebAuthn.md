---
title: "WebAuthn"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/WebAuthn"
license: "GFDL-1.3-or-later"
categories: ["Authentication"]
revision: 888655
updated: "2026-10-24"
---

# WebAuthn

**Related articles**

- [Universal 2nd Factor](Universal_2nd_Factor.md)
- [Security](Security.md)

[Web Authentication (WebAuthn)](https://en.wikipedia.org/wiki/WebAuthn), commonly referred to as [passkeys](https://en.wikipedia.org/wiki/Passkey), is an authentication method for the Web that does not use passwords, but instead a USB dongle and usually some biometrics.

WebAuthn itself is a standard published by the [W3C](https://en.wikipedia.org/wiki/W3C) and developed as part of the [FIDO2 Project](https://en.wikipedia.org/wiki/FIDO2), whose goal is a standardized way to log into services that resists to attacks like phishing, man-in-the-middle, and malware. (This is achieved by replacing passwords with public-key cryptography.)

## FIDO2 vs U2F

FIDO2 is the successor of the FIDO Universal 2nd Factor [U2F](Universal_2nd_Factor.md) legacy protocol, which is only designed to act as a second factor to strengthen existing username/password-based login flows.

Similar to legacy U2F, Web Authentication is resilient to verifier impersonation, that is, it is resistant to active man-in-the-middle-attacks, but unlike U2F, WebAuthn does not require a traditional password. Moreover, a roaming hardware authenticator is resistant to malware since the private key material is at no time accessible to software running on the host machine.

## Authentication for websites

WebAuthn/FIDO2 is supported by major sites like Google, Facebook, Twitter, or GitHub. See <https://www.dongleauth.com/> to find other websites and links to setup documentation. Major sites offer different WebAuthn variants but may first offer Passkeys authentication, since that allows to transiently synchronize credentials to a cloud-based account instead of relying on a separate hardware authenticator or password manager.

Modern browsers like Firefox and Chromium support WebAuthn authentication standalone, additional dependencies are not required.

For a demo site to test the WebAuthn authentication process, see <https://webauthn.io/>.

## Local Linux authentication (PAM)

For using U2F authentication see [U2F](Universal_2nd_Factor.md).

### Using a FIDO2 authenticator for local login

The FIDO2 specification includes an extension called HMAC Secret Extension (hmac-secret), which allows the secure use of a shared secret stored on the authenticator for local authentication.

One of the easiest ways to setup the local authentication process with FIDO2 is through the use of [systemd-homed](Systemd-homed.md) and the setup options of [homectl](Systemd-homed.md#setup-user-with-fido2-hmac-secret-for-authentication-and-encryption).

## Alternative backends

FIDO2 can be without a dedicated USB dongle by emulating such a device.

### Using TPM as a FIDO device

[linux-id](https://aur.archlinux.org/packages/linux-id/) (AUR) or [passkeyd](https://aur.archlinux.org/packages/passkeyd/) (AUR) can provide a [TPM](Trusted_Platform_Module.md)-backed FIDO2 pseudo-device; the former has optional [fprint](Fprint.md) integration for more secure fingerprint-based usage.

### Software-only

[passkeyd](https://aur.archlinux.org/packages/passkeyd/) (AUR) and [passkeez](https://aur.archlinux.org/packages/passkeez/) (AUR) support systems that lack a [TPM](Trusted_Platform_Module.md).

## Support

- [Chromium](Chromium.md): supported since v70
- [Firefox](Firefox.md): supported since v60
- [bitwarden](https://archlinux.org/packages/?name=bitwarden): the web extension [firefox-extension-bitwarden-bin](https://aur.archlinux.org/packages/firefox-extension-bitwarden-bin/) (AUR), [bitwarden-chromium](https://aur.archlinux.org/packages/bitwarden-chromium/) (AUR) enables saving passkeys directly in the vault without the need for a security key.
- [KeePassXC](KeePass.md)
- [pass](Pass.md) with [passless](https://aur.archlinux.org/packages/passless/) (AUR)

## See also

- <https://fidoalliance.org/specs/fido-v2.0-rd-20180702/fido-client-to-authenticator-protocol-v2.0-rd-20180702.html>
- <https://fidoalliance.org/specs/fido-v2.0-rd-20180702/fido-client-to-authenticator-protocol-v2.0-rd-20180702.html#sctn-hmac-secret-extension>
- [Passkeys: a shattered dream](https://fy.blackhats.net.au/blog/2024-04-26-passkeys-a-shattered-dream/)
