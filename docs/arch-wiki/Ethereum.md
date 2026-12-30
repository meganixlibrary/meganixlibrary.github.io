---
title: "Ethereum"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Ethereum"
license: "GFDL-1.3-or-later"
categories: ["Cryptocurrencies"]
revision: 858293
updated: "2025-12-21"
---

# Ethereum

The [Ethereum Project](https://ethereum.org/) provides an open-source, distributed, blockchain-based platform for so-called [smart contracts](https://en.wikipedia.org/wiki/smart_contracts).

## Clients

> **This article or section needs expansion.** **Reason:** Note several implementations exist in non-/AUR packages, configuration, tips, troubleshooting etc. (Discuss in [Talk:Ethereum](https://wiki.archlinux.org/title/Talk:Ethereum))

### Go Ethereum

[Go Ethereum](https://geth.ethereum.org/), the official Go implementation of the Ethereum protocol, is available as the [go-ethereum](https://archlinux.org/packages/?name=go-ethereum) package.

Create an account with `geth account new`.

The client can be started with `geth`, and it will proceed to download several gigabytes of blockchain data. This will take a very long time. This time can be shortened with

```
$ geth --syncmode full --cache=1024
```

Higher cache values appear to speed up the process more[\[1\]](https://ethereum.stackexchange.com/questions/603/help-with-very-slow-mist-sync#3805).

Optionally, start the client with `geth console` to get a JavaScript console for more meaningful interaction. This console can then be attached-to from another terminal or remotely with `geth attach [hostname:port defaults to localhost]`.

To check balances in the console or attach modes, use `web3.fromWei(eth.getBalance(eth.coinbase), "ether")`.

To start CPU mining, use `geth --mine`. This is far less efficient than GPU mining, and ethereum.org does not recommend it.

#### GPU Mining with geth

> **This article or section needs expansion.** **Reason:** There is a way to make a 3rd party Ethereum miner work with geth. (Discuss in [Talk:Ethereum](https://wiki.archlinux.org/title/Talk:Ethereum))

GPU mining with geth has been discontinued.

### Ethereum Wallet

You can [install](Help/Reading.md#installation-of-packages) the Ethereum Wallet via the [mycrypto-bin](https://aur.archlinux.org/packages/mycrypto-bin/) (AUR) package.
