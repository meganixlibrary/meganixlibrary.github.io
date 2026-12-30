---
title: "Teltonika RUTxxx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Teltonika_RUTxxx"
license: "GFDL-1.3-or-later"
categories: ["Modems"]
revision: 742094
updated: "2022-08-18"
---

# Teltonika RUTxxx

Teltonika Modems enable internet connection using GSM, 3G or LTE networks. They run [OpenWrt](https://en.wikipedia.org/wiki/OpenWrt) based, feature rich, open source firmware.

## Command Line Interface (CLI)

Modem can be accessed via command line interface ([CLI](https://wiki.teltonika-networks.com/view/Command_line_interfaces))

## Communicate with the modem via gsmctl

From [CLI](https://wiki.teltonika-networks.com/view/Command_line_interfaces) communication with the modem is possible with [gsmctl](https://wiki.teltonika-networks.com/view/Gsmctl_commands). The programm can be used to gather network information.

```
$ gsmctl -h
```

To see options.

> **Tip:** gsmctl also enables sending Hayes AT commands to the modem.

## SMS

SMS can be sent with [gsmctl](https://wiki.teltonika-networks.com/view/Gsmctl_commands)

> **Tip:** As mobile data often is limited, to monitor data usage [VnStat](VnStat.md) is a good option.

## See also

- There is a very good [wiki](https://wiki.teltonika-networks.com) by Teltonika.
- The manufacturer provides a [sofware development kit](https://wiki.teltonika-networks.com/view/Software_Development_Kit)
- Modems can be configured to be controlled with SMS
- Configuration is possible with [UCI commands](https://wiki.teltonika-networks.com/view/UCI_command_usage)
