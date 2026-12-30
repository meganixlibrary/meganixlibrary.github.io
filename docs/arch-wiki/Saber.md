---
title: "Saber"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Saber"
license: "GFDL-1.3-or-later"
categories: ["Note-taking software"]
revision: 794881
updated: "2023-12-21"
---

# Saber

**Related articles**

- [Xournal++](Xournal++.md)

Saber is an open source cross platform handwritten notes app licensed under [GPLv3.0](https://github.com/adil192/saber/blob/main/LICENSE.md).

## Installation

> **Warning:** Flutter guidelines are still being drafted [User:Gromit/Flutter package guidelines](https://wiki.archlinux.org/title/User:Gromit/Flutter_package_guidelines), many issues with building flutter packages have been found, and manual intervention is required, using an AUR helper will most likely fail to build and install *saber*

[Install](Help/Reading.md#installation-of-packages) the [saber](https://aur.archlinux.org/packages/saber/) (AUR) package, please read [#Building](Saber.md#building) for steps to successfully build the *saber* package.

> **Note:** Saber package is currently outdated due to flutter build problems, package can not be updated until fixed.

### Building

Due to complications with flutter, *saber* requires manual intervention to build the package.

> **Note:** The following commands **must** be run by the user which is building the package, otherwise the package will still fail to build.

1. [Install](Help/Reading.md#installation-of-packages) [flutter](https://aur.archlinux.org/packages/flutter/) (AUR) and [rustup](https://archlinux.org/packages/?name=rustup).
2. Set the stable toolchain as the default, to prevent flutter throwing an error:
   ```
   $ rustup default stable
   ```
3. Fix known flutter issues on Arch Linux:
   ```
   $ git config --global --add safe.directory /opt/flutter
   ```

   See [User:Gromit/Flutter package guidelines#Ownership problems, or permission denial](https://wiki.archlinux.org/title/User:Gromit/Flutter_package_guidelines#Ownership_problems,_or_permission_denial) for more information.

## Configuration

*Saber* is a [graphical User Interface (GUI)](https://en.wikipedia.org/wiki/graphical_user_interface), all configuration is done via the settings menu on the left sidebar.

### Integration with nextcloud

Saber provides an integration with [nextcloud](Nextcloud.md) to allow synchronisation of notes between multiple devices. It also provides redundancy which removes the worry of notes being lost due to device failure.

By default, Saber is configured to use [saber's official instance](https://nc.saber.adil.hanney.org) provided by the upstream developer [Adil Hanney](https://adil.hanney.org/).

#### Using the default nextcloud instance

- [Register an account](https://nc.saber.adil.hanney.org/index.php/apps/registration/) (if you have not done so already)
- Open the *Settings* menu on the right toolbar (settings icon)
- Click the *Logged out* widget at the top of the settings page, this will bring you to the *Login* page
- Enter the email address and password you used when you registered your account, the encryption password should be a password unique to you, which will only be stored on your client, this is used as a key to encrypt and decrypt the notes you write for privacy, you must remember this otherwise you will not be able to decrypt your notes on other devices.

> **Note:** By registering an account and logging in from the saber app, you agree to the saber privacy policy [\[1\]](https://github.com/adil192/saber/blob/main/privacy_policy.md)

#### Using a third party nextcloud instance

Nextcloud has multiple [providers](https://github.com/nextcloud/providers#providers) which you can pick from, or use a provider which is not listed here.

Saber's official nextcloud instance is stock and contains no modifications to the API, allowing you to use any provider which has not modified nextcloud's protocol.

To use a third party nextcloud provider, register an account on the corresponding web interface, and then follow the same login instructions in [#Using the default nextcloud instance](Saber.md#using-the-default-nextcloud-instance), ensure to check the *I want to use a Custom Nextcloud Server* box, and then enter the providers url in the *Custom server URL* box, otherwise you will not be able to authenticate.

> **Note:** Using a third party nextcloud instance means you must agree to their terms of service and privacy policy, along with the privacy policy from upstream.

#### Self hosting a nextcloud instance

If you would like to self host the nextcloud instance for saber, follow the installation guide [Nextcloud#Installation](Nextcloud.md#installation) and then the setup/configuration guide [Nextcloud#Configuration](Nextcloud.md#configuration).

After your instance is setup, create yourself a user and follow the same login instructions in [#Using the default nextcloud instance](Saber.md#using-the-default-nextcloud-instance), ensure you check *I want to use a Custom Nextcloud Server*, and enter the url of your nextcloud instance in the *Custom server URL* box.
