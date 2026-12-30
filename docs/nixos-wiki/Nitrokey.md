---
title: "Nitrokey"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Nitrokey"
license: "MIT"
updated: "2026-09-13"
revision: 34651
categories: ["Hardware"]
---

# Nitrokey

This article describes how you can use your [Nitrokey](https://en.wikipedia.org/wiki/Nitrokey) with NixOS.

There are multiple variants of Nitrokeys, with the newest being the "Nitrokey 3". Different products support different security operations like FIDO2, One-Time-Passwords and S/MIME and OpenPGP key handling [^1].

## Installation

While Nitrokey devices operate via USB (a standard port & protocol), to use it in a meaningful way, udev rules need to be added to the system to make the USB device available to regular users.

### Shell

Depending on your Nitrokey device, there are different CLI applications to interact with it.

- [`nitrocli`](https://search.nixos.org/packages?show=nitrocli) (CLI) and [`nitrokey-app`](https://search.nixos.org/packages?show=nitrokey-app) (GUI) for *Nitrokey Pro* and *Nitrokey Storage*
- [`pynitrokey`](https://search.nixos.org/packages?show=pynitrokey) (CLI) and [`nitrokey-app2`](https://search.nixos.org/packages?show=nitrokey-app2) (GUI) for *Nitrokey 3*.

> **Note:** You will not be able to interact with Nitrokey devices unless you include appropriate udev rules on your system or have elevated privileges.

### System Setup

To make Nitrokey devices usable by regular users, enable the appropriate hardware option. This will set up correct udev rules.

```nix
hardware.nitrokey.enable = true;
```

## Tips and Tricks

### GPG Support

> **This Section needs to be expanded.**

```nix
programs = {
  ssh.startAgent = false;
  gnupg.agent = {
    enable = true;
    enableSSHSupport = true;
  };
};
```

### KeePassXC

[KeePassXC](https://keepassxc.org/) supports securing a password database with Nitrokey hardware tokens. The [official Nitrokey documentation](https://docs.nitrokey.com/software/nk-app2/keepassxc) has details on how a Nitrokey device must be set up to work with KeePassXC.

However, some NixOS Options should be set to make it work:

```nix
services.pcscd.enable = true;
environment.systemPackages = [ pkgs.nitrokey-app2 ];
```

### FIDO2

Nitrokey devices with FIDO2 support (*Nitrokey 3*, *Nitrokey FIDO2*) can unlock LUKS volumes and authenticate PAM services such as `sudo` or the GNOME Display Manager.

> **Warning:** Losing the key locks you out of every service configured below. Keep the LUKS passphrase and a second factor available.

#### LUKS unlock

Enroll the key in a free LUKS slot of every encrypted device:

```shell
systemd-cryptenroll --fido2-device=auto /dev/disk/by-uuid/38f1c94c-5dfa-4e0a-8ec0-ae78126ac3c0
```

Then point the initrd at it:

```nix
boot.initrd.luks.devices."crypted" = {
  device = "/dev/disk/by-uuid/38f1c94c-5dfa-4e0a-8ec0-ae78126ac3c0";
  crypttabExtraOpts = [ "fido2-device=auto" ];
};
```

> **Note:** `crypttabExtraOpts` is only used with the systemd stage 1 initrd (`boot.initrd.systemd.enable`, the default). The passphrase prompt stays available as a fallback when no key is plugged in.

#### PAM: sudo and GDM login

Register the key for your user. [`pam_u2f`](https://search.nixos.org/packages?show=pam_u2f) reads `$XDG_CONFIG_HOME/Yubico/u2f_keys` (i.e. `~/.config/Yubico/u2f_keys`) by default:

```shell
mkdir -p ~/.config/Yubico
nix-shell -p pam_u2f --run pamu2fcfg > ~/.config/Yubico/u2f_keys
```

Touch the key when it blinks. Append additional keys with `pamu2fcfg -n >> ~/.config/Yubico/u2f_keys`.

Enable the module and the PAM services you want to protect:

```nix
security.pam.u2f = {
  enable = true;
  cue = true; # ask to touch the device
  # A system-wide mapping file can be set instead of the per-user one:
  # settings.authfile = "/etc/u2f_keys";
};

security.pam.services.gdm-password.u2f.enable = true;
security.pam.services.sudo.u2f.enable = true;
```

> **Note:** The default `security.pam.u2f.control` is `sufficient`: touching the key replaces the password. Set it to `required` for two-factor authentication.

#### Lock the session when the key is removed

Nitrokey devices use the USB vendor ID `20a0`:

```nix
services.udev.extraRules = ''
  ACTION=="remove", ENV{ID_BUS}=="usb", ENV{ID_VENDOR_ID}=="20a0", \
    RUN+="${pkgs.systemd}/bin/loginctl lock-sessions"
'';
```

## References

[^1]: <https://en.wikipedia.org/wiki/Nitrokey#Technical_features>
