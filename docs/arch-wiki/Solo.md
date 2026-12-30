---
title: "Solo"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Solo"
license: "GFDL-1.3-or-later"
categories: ["Smartcards", "Universal 2nd Factor"]
revision: 816128
updated: "2024-09-09"
---

# Solo

**Related articles**

- [Smartcards](Smartcards.md)
- [Universal 2nd Factor](Universal_2nd_Factor.md)

The [Solo](https://solokeys.com/) (or SoloKey) is a small [USB security token](https://en.wikipedia.org/wiki/Security_token) supporting [Universal 2nd Factor](https://en.wikipedia.org/wiki/Universal_2nd_Factor) (U2F) requests, thus acting as a second factor for authentication. It also supports the newer [FIDO2](https://en.wikipedia.org/wiki/FIDO2_Project) standard allowing for passwordless logins.

Compared to a [YubiKey](YubiKey.md) it offers less features, but supports firmware upgrades to extend the functionality in the future. The key-hardware and software are released as [open source](https://github.com/solokeys). The keys are distributed in different form factors and two versions: Solo V1 (STM32L432 chip) and Solo V2 (LPC55S69 chip).

## Installation

Special drivers are not required for the key to work. It is recommended to install the Solo software and upgrade the firmware of your Solo.

### Upgrading the firmware

> **This article or section is out of date.** **Reason:** project is now available as [solo1-cli](https://github.com/solokeys/solo1-cli) and [solo2-cli](https://github.com/solokeys/solo2-cli) (Discuss in [Talk:Solo](https://wiki.archlinux.org/title/Talk:Solo))

Managing your Solo V1, e.g. upgrading the firmware or setting a PIN, can be performed with the [solo1](https://aur.archlinux.org/packages/solo1/) (AUR) package. After installing the package, first check if your key is detected:

`$ solo ls`
```
:: Solos
123456XXXXXX: SoloKeys Solo 3.0.1
```

Then you can use `solo key update` to perform a firmware upgrade, `solo key set-pin` to set a PIN, and `solo key change-pin` to change your pin.

### Test the Solo in your browser

Visit the [Webauthn demo](https://webauthn.io/), type in a username and click on "Register". Your Solo's LED will flash until you click it. After that, you can login to the page only using your Solo, no need for username or password.

## See also

- [SoloKeys Official Website](https://solokeys.com/)
- [Solo Technical Documentation](https://docs.solokeys.io/solo/)
