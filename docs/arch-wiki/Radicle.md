---
title: "Radicle"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Radicle"
license: "GFDL-1.3-or-later"
categories: ["Git web interfaces", "Commands", "Peer-to-peer"]
revision: 876450
updated: "2026-05-25"
---

# Radicle

**Related articles**

- [Git](Git.md)
- [Forgejo](Forgejo.md)

"[Radicle](https://radicle.xyz) is an open source, peer-to-peer code collaboration stack built on Git. Unlike centralized code hosting platforms, there is no single entity controlling the network. Repositories are replicated across peers in a decentralized manner, and users are in full control of their data and workflow." - from [radicle.xyz](https://radicle.xyz).

See [upstream documentation](https://radicle.xyz/guides) for any missing parts.

Radicle, though great, has some notable missing features compared to [Forgejo](Forgejo.md):

- The web frontend is purely **read-only**, interaction is done only via the [CLI](https://en.wikipedia.org/wiki/command-line_interface) or the [desktop application](https://app.radicle.xyz/nodes/iris.radicle.xyz/rad:z4D5UCArafTzTQpDZNQRuqswh3ury).
- No "releases". Unless you count git tags.
- No built-in "project management", e.g [kanban](https://en.wikipedia.org/wiki/kanban). See [#Planning board/kanban](Radicle.md#planning-boardkanban).
- Relatively simple issue management with assigning, commenting, reacting & tagging.
  - No "milestones", "due date" or "dependencies".
- No bundled [package registries](https://forgejo.org/docs/latest/user/packages/), you will have to use a separate programs.

If you're alright without those features, or find the minimalism itself a feature, then continue on.

> **Note:** Not to be confused with the CalDav server [Radicale](Radicale.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [radicle](https://archlinux.org/packages/?name=radicle) package.

## Configuration

First we need to generate our Radicle DID (Decentralized Identifier):

```
$ rad auth 
```

We can also query the DID with:

```
$ rad self
```

To be able to have any [peer-to-peer](Category/Peer-to-peer.md) communications, we need to have our node up and running. If you did *NOT* set a key passphrase, then you can [start/enable](Help/Reading.md#control-of-systemd-units) `radicle-node.service` [user unit](Systemd/User.md), otherwise you will need to start it manually to provide the passphrase.

```
$ rad node start
```

We can query the node's status with:

```
$ rad node status
```

## Usage

Radicle manages issues and content distribution, but the core is still [git](Git.md), so make sure you're familiar with it.

In an already initialized git repository, create a globally unique Repository ID (RID).

```
$ rad init
```

This creates a new remote "rad".

```
$ git remote show rad
```

We can now locally or remotely clone the repository with the shown "Fetch URL". We can also emit the "//" from the command.

```
$ rad clone rad:z3gqcJUoA1n9HaHKufZs5FCSGazv5
```

The example RID is for [heartwood](https://app.radicle.xyz/nodes/iris.radicle.xyz/rad%3Az3gqcJUoA1n9HaHKufZs5FCSGazv5), the backbone for radicle.

We can also just seed the repository without checking it out.

```
$ rad seed rad:z3gqcJUoA1n9HaHKufZs5FCSGazv5
```

And to stop seeding:

```
$ rad unseed rad:z3gqcJUoA1n9HaHKufZs5FCSGazv5
```

The seeded repositories storage directory is mentioned in `rad self` as "Home" => "Storage". We can list all, including seeded, repositories with:

```
$ rad ls --all
```

### Managing Issues

Radicle bundles issues with the repository.

```
$ rad issue
```

## Seed node Setup

Node uptime isn't guaranteed for regular users, so having a dedicated server to [seed](https://en.wikipedia.org/wiki/Glossary_of_BitTorrent_terms#Seed_.2F_seeding) your repository is a good idea.

Also see [upstream guide](https://radicle.xyz/guides/seeder).

Instead of running `rad seed` for every new repository you might create. It's simpler to "follow" your node to automatically seed every published repository.

```
$ rad follow 
```

### Frontend Web Server Setup

Since radicle is decentralized, there is no real need for a server, but for users not using radicle, it can be used to introduce them and to clone with regular [git](Git.md).

Note that the frontend is purely **read-only**. You can not "log in" nor create issues with it.

Frontend maintained by the core team: <https://app.radicle.xyz/>

[Install](Help/Reading.md#installation-of-packages) the [radicle-httpd-bin](https://aur.archlinux.org/packages/radicle-httpd-bin/) (AUR)

## Tips and tricks

### CI/CD

See [radicle-ci-broker](https://app.radicle.xyz/nodes/rosa.radicle.xyz/rad%3AzwTxygwuz5LDGBq255RA2CbNGrz8).

### Migrating from github/gitlab

See [radicle-migration-tool](https://app.radicle.xyz/nodes/seed.radicle.gr/rad:z2UyZq9x68YFvZ4xrKf1JbQD3pmRU).

### Planning board/kanban

See [radicle-planning-boards](https://app.radicle.xyz/nodes/seed.radicle.gr/rad:z2BdUVZFvHdxRfdtGJQdSH2kyXNM6).

## See also

- [grasp](https://gitgrasp.com/) - distributed git based on nostr [\[1\]](https://github.com/nostr-protocol/nips/blob/master/34.md).
