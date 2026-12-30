---
title: "Tillitis TKey"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Tillitis_TKey"
license: "GFDL-1.3-or-later"
categories: ["Smartcards", "Universal 2nd Factor"]
revision: 849893
updated: "2025-10-20"
---

# Tillitis TKey

**Related articles**

- [Smartcards](Smartcards.md)
- [Universal 2nd Factor](Universal_2nd_Factor.md)

The [TKey](https://www.tillitis.se/products/tkey/) is an [Open-source hardware](https://en.wikipedia.org/wiki/Open-source_hardware) and open source software [USB security key](https://en.wikipedia.org/wiki/Security_token) that can support use cases such as [SSH](Secure_Shell.md) login, Ed25519 [digital signing](https://en.wikipedia.org/wiki/Digital_signature), Root of Trust, [FIDO2](https://en.wikipedia.org/wiki/FIDO2_Project), and more. The software, and board designs, FPGA verilog and firmware for the TKey are released by [Tillitis](https://github.com/tillitis).

The [threat model](https://en.wikipedia.org/wiki/Threat_model), such as assumptions on trust and attack vectors, for the TKey is [specified by Tillitis](https://github.com/tillitis/tillitis-key1/blob/main/doc/threat_model/threat_model.md).

As the TKey has no persistent storage its output are calculated from any input and a unique device secret (UDS), see [Tillitis TKey Developer Handbook](https://dev.tillitis.se/intro/). Every time the TKey is plugged into the computer a device app has to be loaded onto it. When the device app is loaded, the TKey calculates a Compound Device Identifier (CDI) based on a hash of the device app binary code, the UDS and possibly a User Supplied Secret (USS). The CDI is then available for use by the device app, for example to derive a private key from.

> **Warning:** If the code of the device app changes, also the CDI will change. This cuts your access to any account for which you used the TKey with this particular device app. For example, if you use TKey for [ssh](Secure_Shell.md) with tkey-ssh-agent version 41 and you upgrade to tkey-ssh-agent version 42 (in which the device app changed) you end up locked out of your ssh accounts. The package version should be [backed-up](System_maintenance.md#backup) and prevented from upgrades, see [Pacman#Skip package from being upgraded](https://wiki.archlinux.org/title/Pacman#Skip_package_from_being_upgraded).

## First usage

The TKey identifies with the device signature:

`$ lsusb | grep Tillitis`
```
Bus 008 Device 001: ID 1207:8887 Tillitis MTA1-USB-V1
```

and is accessible at a serial port like `/dev/ttyACM0`. To use the TKey, add yourself to the `uucp` [user group](Users_and_groups.md#group-management).

It is preferred to use a [udev](Udev.md) rule for the vendor `1207` and the product `8887` instead that makes the device [writable for a user](Udev.md#allowing-regular-users-to-use-devices).

### Verification with tkey-verification

To test if the device is properly set-up, it is recommended to run the vendor provided [tkey-verification](https://github.com/tillitis/tkey-verification/) program, packaged in [tkey-verification-bin](https://aur.archlinux.org/packages/tkey-verification-bin/) (AUR). Apart from a functionality check of the TKey, the software also verifies that the TKey contains the same firmware as at the time of production so the firmware on the TKey has not been altered.

`$ tkey-verification verify`
```
...
TKey is genuine!
```

## Applications

This section describes usage of some available tools.

### tkey-ssh-agent

The TKey may authenticate SSH agent requests with [tkey-ssh-agent](https://aur.archlinux.org/packages/tkey-ssh-agent/) (AUR). To print its public [ssh](Secure_Shell.md) key:

```
$ tkey-ssh-agent --show-pubkey
```

An additional user supplied secret (USS) can be provided either with `--uss` (requiring a [pinentry](GnuPG/gpg-agent.md#pinentry) program) or with `--uss-file` command-line arguments to *tkey-ssh-agent*. The USS determines the ssh public key, that means providing a different USS will output a different key. If, for instance, the USS that was used to generate a public ssh key is `--uss "arch, btw"`, this USS shall be typed into the pinentry prompt when authenticating to the server that uses this public key.

To start the ssh agent:

```
$ tkey-ssh-agent --agent-socket $XDG_RUNTIME_DIR/tkey_ssh_agent.sock
```

#### Use both tkey-ssh-agent and ssh-agent

Openssh can be configured (see [ssh_config(5)](https://man.archlinux.org/man/ssh_config.5)) to authenticate only some connections with `tkey-ssh-agent` and default to `ssh-agent` for other ssh connections. To use the TKey to authenticate a connection to a certain host set the ssh configuration option `IdentityAgent` to the socket path of the tkey-ssh-agent:

`~/.ssh/config`
```
Host aur.archlinux.org
  User aur
  IdentityAgent /run/user/1000/tkey-ssh-agent/sock
```

The above example would ask to authenticate to `aur.archlinux.org` with the TKey, assuming its `--agent-socket` is the above configured `IdentityAgent` path.

If `tkey-ssh-agent` is [started](Help/Reading.md#control-of-systemd-units)/managed with the `tkey-ssh-agent.service` (provided as part of the [tkey-ssh-agent](https://aur.archlinux.org/packages/tkey-ssh-agent/) (AUR) package) as a [Systemd/User](Systemd/User.md) unit, then the socket path is the value of `$XDG_RUNTIME_DIR/tkey-ssh-agent/sock`.
