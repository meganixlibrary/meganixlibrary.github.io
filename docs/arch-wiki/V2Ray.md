---
title: "V2Ray"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/V2Ray"
license: "GFDL-1.3-or-later"
categories: ["Proxy servers"]
revision: 847886
updated: "2025-10-02"
---

# V2Ray

[V2Ray](https://github.com/v2fly/v2ray-core) is the core tool of Project V, which is mainly responsible for the realization of network protocols and functions, and communicates with other Project V.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [v2ray](https://archlinux.org/packages/?name=v2ray) package.

## Configuration

V2Ray configuration is done with a [JSON](https://en.wikipedia.org/wiki/JSON) formatted file. See [Config Reference](https://www.v2fly.org/en_US/config/overview.html). There are several methods of configuration, please visit [V2Ray Beginner's Guide](https://guide.v2fly.org/en_US/advanced/wss_and_web.html) for detail.

## Usage

### From the command line

V2Ray is started with the `v2ray` command. Run `v2ray help` and `v2ray help run` to see its command line help.

### Service management

[Start/enable](Help/Reading.md#control-of-systemd-units) `v2ray.service`.

## Tips and tricks

### Routing rules

See [Routing of V2Ray](https://guide.v2fly.org/en_US/basics/routing/basics_routing.html).

The preset routing rule files are `geosite.dat` and `geoip.dat` in `/usr/share/v2ray`. They are provided by the [v2ray-domain-list-community](https://archlinux.org/packages/?name=v2ray-domain-list-community) and [v2ray-geoip](https://archlinux.org/packages/?name=v2ray-geoip) packages respectively. These two packages are installed by default as dependencies of [v2ray](https://archlinux.org/packages/?name=v2ray).

#### Replacing the preset routing rule files

There are ready-made packages for some routing rule files. For example, you can install the [v2ray-rules-dat-git](https://aur.archlinux.org/packages/v2ray-rules-dat-git/) (AUR) package for [@Loyalsoldier/v2ray-rules-dat](https://github.com/Loyalsoldier/v2ray-rules-dat).

For routing rule files without ready-made packages, you can [create packages](https://wiki.archlinux.org/title/Creating_packages) and install or remove [v2ray-domain-list-community](https://archlinux.org/packages/?name=v2ray-domain-list-community) and [v2ray-geoip](https://archlinux.org/packages/?name=v2ray-geoip) [without removing the dependent package](https://wiki.archlinux.org/title/Pacman#Removing_packages) and put the routing rule files in the `/usr/share/v2ray` directory.

> **Warning:** Replacing `geosite.dat` and `geoip.dat` directly may cause [file conflicts](https://wiki.archlinux.org/title/Pacman#%22Failed_to_commit_transaction_%28conflicting_files%29%22_error).

### Multiple configs

With multiple configs, it's convenient to achieve things like dropping new [inbounds](https://www.v2fly.org/en_US/config/inbounds.html) to the config directory without having to touch the master config.

#### Rules of multiple configs

- For [top-level objects](https://www.v2fly.org/en_US/config/overview.html#overview), objects in the latter config file override or supplement the former.
- [Inbounds](https://www.v2fly.org/en_US/config/inbounds.html) and [outbounds](https://www.v2fly.org/en_US/config/outbounds.html) are array structures, they have special rules:
  - If arrays in the latter config file have 2 or more elements, arrays in the latter config file overwrite the former config file.
  - If arrays in the latter config file have only 1 element, overwrite the original element with the same tag; if the element cannot be found:
    - For [inbounds](https://www.v2fly.org/en_US/config/inbounds.html), add them to the end.
    - For [outbounds](https://www.v2fly.org/en_US/config/outbounds.html), add them to the front; if the name of config file contains `tail`, add the [outbounds](https://www.v2fly.org/en_US/config/outbounds.html) to the end.

#### Enable multiple configs with systemd

To enable multiple configs with [systemd](Systemd.md), you can create the following [drop-in file](Systemd.md#drop-in-files):

`/etc/systemd/system/v2ray.service.d/multi_config.conf`
```
ExecStart=
ExecStart=/usr/bin/v2ray run -confdir /absolute/path/to/dir/
```

## Troubleshooting

### Failed with result 'exit-code'

If you see this error in the log: `Failed with result 'exit-code'`, it is because V2Ray does not have write permission to /var/log/v2ray/access.log. Use the following command to solve the problem.

```
chown -R nobody /var/log/v2ray
```

## See also

- [V2Fly offical Website & Documentation](https://www.v2fly.org/en_US)
- [V2Ray Beginner's Guide](https://guide.v2fly.org/en_US)
- [Qv2ray official Website & Documentation](https://qv2ray.net)
