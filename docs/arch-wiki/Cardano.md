---
title: "Cardano"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cardano"
license: "GFDL-1.3-or-later"
categories: ["Cryptocurrencies"]
revision: 857664
updated: "2025-12-20"
---

# Cardano

[Cardano](https://cardano.org/) is an open-source blockchain platform based on proof-of-stake. Its flagship cryptocurrency is [Ada](https://cardano.org/what-is-ada/).

## Running a node

[Install](Help/Reading.md#installation-of-packages) [cardano-node](https://aur.archlinux.org/packages/cardano-node/) (AUR) or [cardano-node-bin](https://aur.archlinux.org/packages/cardano-node-bin/) (AUR), which will also install `cardano-node.service` which can then be [started](Help/Reading.md#control-of-systemd-units).

By default, the logging is quite verbose. If you would like to tune that down, find the appropriate configuration file (likely `mainnet-config.json` under `/var/lib/cardano-node/config` and make changes like:

```
"TracingVerbosity": "MinimalVerbosity",
"minSeverity": "Warning",
```

## Using a wallet

There are several [wallets](https://cardano.org/what-is-ada#wallets) that support Ada. Not mentioned on the site is the CLI tool, `cardano-wallet`.

### cardano-wallet

[Install](Help/Reading.md#installation-of-packages) either [cardano-wallet](https://aur.archlinux.org/packages/cardano-wallet/) (AUR) or [cardano-wallet-bin](https://aur.archlinux.org/packages/cardano-wallet-bin/) (AUR). The latter will also install a systemd service, so you can [start](Help/Reading.md#control-of-systemd-units) `cardano-wallet.service` (after also starting the node).

Again, the default logging is quite verbose, and also the wallet will simply stay in memory by default. If you wish to tune down the logging, and write the wallet to disk, [edit](Systemd.md#editing-provided-units) the systemd service file:

`cardano-wallet.service`
```
[Unit]
Description=Cardano wallet
Requires=network.target

[Service]
Type=simple
EnvironmentFile=/etc/conf.d/cardano-node
ExecStart=cardano-wallet serve --mainnet \
    --log-level WARNING \
    --database /path/to/your/wallet \
    --node-socket $SOCKET_PATH
KillSignal=SIGINT
Restart=always
RestartSec=60
User=cardano
TimeoutStopSec=90

[Install]
WantedBy=multi-user.target
```
