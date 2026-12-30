---
title: "Chuncord"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Chuncord"
license: "GFDL-1.3-or-later"
categories: ["File sharing"]
revision: 863795
updated: "2026-02-03"
---

# Chuncord

**Related articles**

- [Discord](Discord.md)

Chuncord is a free and open source command line tool, licensed under [EUPLv1.2](https://git.lemonsh.moe/lemon/chuncord/src/branch/master/LICENSE) (European Union Public License) which allows uploading files larger than the 25MB upload limit to [Discord](Discord.md)'s content delivery network (CDN) by splitting them into parts. These files can be downloaded using Chuncord as well.

> **Warning:** Chuncord indirectly bypasses the upload limit and thus likely violates the [Discord Terms of Service](https://discord.com/terms). Use at your own risk.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [chuncord](https://aur.archlinux.org/packages/chuncord/) (AUR) package.

## Configuration

Configuration for Chuncord is stored under `$HOME/.config/chuncord/config.toml`, in [TOML](https://toml.io/en/) format.

> **Note:** All configuration options can be modified via the command line interface, upstream has not documented the format of the configuration file, therefore implying this file should not be modified directly.

## Usage

Chuncord uploads file parts using [webhooks](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks). Then, it uploads an index file that contains the filename, file size, and a list of all the file parts. Chuncord can then download the file using that index.

### Adding a Discord webhook

Chuncord allows you to add and manage Discord webhooks to upload files to different channels. Before you are able to upload, you must add a webhook:

```
$ chuncord webhook add <webhook name> <webhook url>
```

#### Default webhook

You can also select a default webhook to use when no webhook is specified.

```
$ chuncord webhook default <webhook name>
```

The default webhook can be changed at any time.

### Uploading files to Discord

Simply run this command:

```
$ chuncord upload -w <webhook name> <file path>
```

Or, if you have set a default webhook, you can omit the `-w` flag:

```
$ chuncord upload <file path>
```

Once the file is uploaded, Chuncord will print index file URL and the MID (message ID). The MID is used to delete an uploaded file. If you want to share the file with someone, you only need to provide the index URL.

### Downloading uploaded files

```
$ chuncord download -o <file path> <index URL>
```

You can omit the file path in order to use the original filename.

Note that to download, you do **not** need to specify any webhook.

### Deleting uploaded files

```
$ chuncord delete -w <webhook name> <message ID>
```

As with uploading, you can omit the webhook in order to use the default one. You need to use the same webhook that the file was uploaded with.

## See also

- [Upstream repository](https://git.lemonsh.moe/lemon/chuncord)
