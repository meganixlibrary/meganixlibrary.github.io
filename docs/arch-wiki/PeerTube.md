---
title: "PeerTube"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PeerTube"
license: "GFDL-1.3-or-later"
categories: ["Multimedia", "Peer-to-peer"]
revision: 765696
updated: "2023-01-30"
---

# PeerTube

From [Wikipedia:PeerTube](https://en.wikipedia.org/wiki/PeerTube):

PeerTube is a free and open-source, decentralized, federated video platform powered by ActivityPub and WebTorrent, that uses peer-to-peer technology to reduce load on individual servers when viewing videos.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [peertube](https://aur.archlinux.org/packages/peertube/) (AUR) package.

## Configuration

Follow the configuration steps of the [production guide](https://github.com/Chocobozzz/PeerTube/blob/develop/support/doc/production.md):

1. Create a database and user with a password in [PostgreSQL](PostgreSQL.md), following the instructions on the GitHub link.
2. Edit the first section of the `/etc/peertube/production.yaml`. Make sure you change the database password to match the one you set earlier.
3. [Start/enable](Help/Reading.md#control-of-systemd-units) the [Redis](Valkey.md) service.
4. If you want to edit the settings through the web UI, you must change the ownership of the configuration folder:
   ```
   # chown -R peertube:peertube /etc/peertube
   ```
5. (Optional) Configure and start a reverse proxy. PeerTube has official support for [nginx](Nginx.md), and the configuration file can be found at
   ```
   /usr/share/webapps/peertube/support/nginx/peertube
   ```

   Make sure you **change the file paths** to the ones used by this package.
6. (Optional) If you are having trouble with getting the package to work, fix possible permissions problems:
   ```
   # chown -R peertube:peertube /var/lib/peertube/
   ```

Finally, [start](Help/Reading.md#control-of-systemd-units) the `peertube` service and point your browser to the URL from the configuration file (<http://localhost:9000> by default without a reverse proxy).

> **Note:** Once an address has been set in the configuration file, e.g. `peertube.example.com`, users can only login from that address, and not from other locations, such as `localhost:9000`.
