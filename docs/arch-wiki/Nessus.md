---
title: "Nessus"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Nessus"
license: "GFDL-1.3-or-later"
categories: ["Networking", "Security testing"]
revision: 751929
updated: "2022-10-10"
---

# Nessus

[Nessus](https://en.wikipedia.org/wiki/Nessus_%28software%29) is a proprietary [vulnerability scanner](https://en.wikipedia.org/wiki/Vulnerability_scanner) available free of charge for personal use. There are [over 40,000 plugins](https://www.tenable.com/plugins/) covering a large range of both local and remote flaws.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [nessus](https://aur.archlinux.org/packages/nessus/) (AUR) package.

## Usage

[Start/enable](Help/Reading.md#control-of-systemd-units) `nessusd.service`.

Access the web interface at <https://localhost:8834> and/or use the commandline interface (`/opt/nessus/sbin/nessuscli`). In most browsers, you will need to manually accept the SSL certificate you created for the server.

## License

Register your email at [the tenable site](https://www.tenable.com/products/nessus/nessus-plugins/obtain-an-activation-code) and wait for your key to be emailed to you.

[Stop](Help/Reading.md#control-of-systemd-units) `nessusd.service` before doing anything with `nessuscli`.

Activate the license:

```
# nessuscli fetch --register Activation Code
```

View your current license activation code:

```
# nessuscli fetch --code-in-use
```

## Plugins update

[Stop](Help/Reading.md#control-of-systemd-units) `nessusd.service` before doing anything with `nessuscli`.

Update the plugins:

```
# nessuscli update --plugins-only
```

## Removal

The package can be removed with [pacman](https://wiki.archlinux.org/title/Pacman#Removing_packages), but files created by Nessus, such as the plugin database it downloads, must be removed manually:

> **Note:** This will delete your Nessus configuration files.

```
# rm -r /opt/nessus
```

## See also

- [The multilanguage official documentation](https://www.tenable.com/products/nessus/documentation)
