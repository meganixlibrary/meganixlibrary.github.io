---
title: "Syncthing"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Syncthing"
license: "GFDL-1.3-or-later"
categories: ["Synchronization", "Peer-to-peer"]
revision: 886483
updated: "2026-09-29"
---

# Syncthing

**Related articles**

- [Resilio Sync](Resilio_Sync.md)
- [Synchronization and backup programs](Synchronization_and_backup_programs.md)

[Syncthing](https://syncthing.net) is an open-source file synchronization client/server application written in [Go](Go.md), which implements its own - equally free - [Block Exchange Protocol](https://docs.syncthing.net/specs/bep-v1.html). All transit communications between syncthing nodes are encrypted using [TLS](https://en.wikipedia.org/wiki/Transport_Layer_Security) and all nodes are uniquely identified with cryptographic certificates.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [syncthing](https://archlinux.org/packages/?name=syncthing) package.

Syncthing provides a [#Web-GUI](Syncthing.md#web-gui) for control and monitoring. [GUI wrappers](https://docs.syncthing.net/users/contrib.html#gui-wrappers) like [#Syncthing-GTK](Syncthing.md#syncthing-gtk) and [#Syncthing Tray](Syncthing.md#syncthing-tray) (provided in separate packages) also exist.

## Running Syncthing

### Starting Syncthing

Run the `syncthing` binary manually from a terminal. The multiple optional parameters are described in [syncthing(1)](https://man.archlinux.org/man/syncthing.1).

> **Note:** You can run multiple copies of syncthing, but only one instance per user as syncthing locks the database to it. Check logs for errors related to locked database.

### Autostarting Syncthing

Syncthing can either be installed as a [systemd system-wide](Systemd.md) service or as a [systemd user](Systemd/User.md) service to run automatically at startup.

#### System service

Running Syncthing as a system service ensures that it is running at startup even if the user has no active session, it is intended to be used on a server. [Enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) the `syncthing@myusername.service` where *myusername* is the actual name of the Syncthing user.

> **Warning:** If running the service for an account where you've configured a non-default [umask](Umask.md), then the default `syncthing@username.service` file will *not* respect that [umask](Umask.md) value, instead using the default for systemd services (typically `0022`, which implies global readability). Notably, any devices which use different permission systems (for example - when using `Syncthing-Fork` on Android) may make files downloaded from that device globally readable by any user on your system if the synchronized directory is not within another directory that your user has exclusive access to.
>
> To set the `umask` in the service for all users, consider using a systemd [drop-in file](Systemd.md#drop-in-files):
>
> `/etc/systemd/system/syncthing@.service.d/override.conf`
> ```
> [Service]
> UMask=0077
> ```
>
> Then, restart any relevant service units.
>
> This will set up all new downloaded files for synchronized directories to be readable and writeable only by the relevant user. Fixing existing files to have more restrictive permissions can be done with a `chmod og-rwx -R <relevant directory here>`. Depending on your usecase, you may want to use slightly more relaxed permissions than "only readable/writable by the specific users with syncthing running" - alter the [umask](Umask.md) values accordingly.
>
> To configure the Syncthing [umask](Umask.md) for a single user, simply add the username after the `@` symbol in the path to the drop-in file to select the appropriate instantiation of the templated systemd unit. This will override the [umask](Umask.md) only when starting the syncthing service for that single user.

> **Note:** If a service account was created explicitly for syncthing (e.g. via `useradd -r`) then ensure that the user has a valid home directory otherwise the service will immediately fail. Syncthing attempts to put configuration files into `$XDG_STATE_HOME/syncthing` or `~/.local/state/syncthing`.

#### User service: on login

Running Syncthing as a *systemd user* service ensures that Syncthing only starts after the user has logged into the system (e.g., via the graphical login screen, or ssh). This method is intended to be used on a (multiuser) computer. To run the user service, [start/enable](Help/Reading.md#control-of-systemd-units) the [user unit](Systemd/User.md) `syncthing.service` (i.e. with the `--user` flag).

#### User service: on boot

The systemd-user service can be started at boot time (i.e. without logging in) using [systemd/User#Automatic start-up of systemd user instances](Systemd/User.md#automatic-start-up-of-systemd-user-instances).

#### User service: on mount

The Syncthing *systemd user* service can be started after a specific (optionally encrypted) device has been mounted, and stopped when the device has been unmounted. To create a user service dependent on a mount point, after the device has been mounted, find the *systemd mount name* by running `systemctl list-units -t mount`. Then create a new service similar to the one below:

`/home/$USER/.config/systemd/user/syncthing.service`
```
[Unit]
Description=Syncthing
BindsTo=run-media-user-and-hash.mount

[Service]
ExecStart=/usr/bin/syncthing

[Install]
WantedBy=run-media-user-and-hash.mount
```

### Syncthing-GTK

[syncthing-gtk](https://aur.archlinux.org/packages/syncthing-gtk/) (AUR) provides a [GTK](GTK.md) graphical user interface, desktop notifications and integration with the file managers [Nautilus](GNOME/Files.md), [Nemo](Nemo.md) and Caja. Syncthing can be launched by Syncthing-GTK: use the interface settings to run syncthing-gtk at startup, and to state whether to launch the syncthing daemon.

> **Note:** When launching the syncthing daemon using both systemd and syncthing-gtk, it might happen that two syncthing instances run concurrently leading to high CPU consumption: one launched by syncthing-gtk, and the other (slightly later) by systemd. To solve this, either avoid launching syncthing using systemd, or configure syncthing-gtk to wait for the syncthing daemon.

### Web-GUI

Syncthing provides a web interface accessible by default on <http://localhost:8384>.

> **Tip:** To access the GUI remotely, see the [FAQ](https://docs.syncthing.net/users/faq.html#how-do-i-access-the-web-gui-from-another-computer).

### Syncthing Tray

[syncthingtray](https://archlinux.org/packages/?name=syncthingtray) complements the Web-GUI by providing a Qt-based system tray icon and desktop notifications. There exists a desktop environment neutral version and a Plasmoid for [Plasma](KDE/installation.md#plasma). It also provides integration with systemd and the [Dolphin](Dolphin.md) file manager.

When you are unsure about configuration it is also advisable to read upstream's [README](https://github.com/Martchus/syncthingtray/blob/master/README.md).

The packages also comes with the *syncthingctl* utility which allows to interact with Syncthing from the command line.

## Configuration

After installation, Syncthing already has a proper start-up configuration although no default sync folder is created. New servers and/or folders can be added by visiting the web interface. For detailed instructions on how to setup a simple network, read [Syncthing's getting started](https://docs.syncthing.net/intro/getting-started.html).

To add a folder to share, click *Add Folder* on the left of web interface. On the left is the list of repositories, which are folders you can choose to share with other nodes. On the right is the list of nodes you have added.

To add another node, click *Add Node* underneath the list of nodes. You will be prompted for their Node ID (which can be found on the other machine by clicking *Edit > Show ID*) as well as a short name and the address. If you specify "dynamic" for the address, the syncthing announce server will be used to automatically exchange addresses between nodes. If you want to know more about Node IDs, including the cryptographic implications, you can read the appropriate [Syncthing documentation page](https://docs.syncthing.net/dev/device-ids.html).

After saving the configuration, the syncthing server restarts automatically. Next, you can either change the configuration of the default node (click its name and then *Edit*), or create a new one to share data with. Simply tick the node you wish to share the data with, and they will have permission to access it.

### Local network setup

In the typical case several machines share a LAN (*Local Area Network*) behind a NAT (*Network Address Translation*) router, it is advised for a versatile configuration to:

- Activate both local and global discovery on each node. This will allow discovery in all situations, including if some of the nodes are mobile devices like laptops or Android phones, and leave the LAN and connect to the internet from the outside. This way they will still be found with global discovery.

- Use a different [listen address port](https://docs.syncthing.net/users/config.html#listen-addresses) for each machine, like `tcp://:22010`, `tcp://:22011`, `tcp://:22012` and so forth. This will differentiate the nodes on the global discovery servers and avoid the *"Connected to myself - should not happen"* message on the other local devices whenever they leave the LAN.

- If running multiple instances for different users on the same machine, set a different port for each user's *localAnnouncePort* (IPv4 broadcasts) as to avoid Syncthing complaints and choose the same *localAnnounceMCAddr* (IPv6 multicasts) as to find other devices on the LAN without global discovery (see [Options Element](https://docs.syncthing.net/users/config.html#options-element)).

- If two instances on the same machine should find each other without global discovery, add `tcp://127.0.0.1:xxxxx` as device's second *address*, e.g., `tcp://127.0.0.1:22001` and `tcp://127.0.0.1:22002` (see [Device Element](https://docs.syncthing.net/users/config.html#device-element)).

- Enable if possible [UPnP](https://en.wikipedia.org/wiki/universal_plug_and_play) port forwarding or manually forward each port to the right machine on the LAN. When a new node is discovered, Syncthing tries to use its configured listening port, *22000* by default. If this port happens to be closed, it will seek another port locally: whenever *NAT traversal* is enabled in Syncthing, it will attempt to use UPnP to map a random external port to the internal listening port chosen, for example *22000*. If UPnP is not supported or if this is not desirable, each port should be manually forwarded to the right machine on the LAN. Eventually, if no open port can be found on both sides, [relaying](https://docs.syncthing.net/users/relaying.html) will be used.

### Tuning for high performance

See [Configuration Tuning](https://docs.syncthing.net/users/tuning).

## Participate in the infrastructure

One can participate in the [Syncthing infrastructure](https://docs.syncthing.net/dev/infrastructure.html) by running a global discovery server or a relay server.

### Running a relay

Syncthing has the ability to connect two devices via a [relay](https://docs.syncthing.net/users/relaying.html) when it is not possible to establish a direct connection between them. Relayed connections are end-to-end encrypted in the usual manner, so the relay has no insight into the connection other than the knowledge of the IP addresses and device IDs.

Anyone can run a [relay server](https://docs.syncthing.net/users/strelaysrv.html) and it will automatically join the [Syncthing relay pool](https://relays.syncthing.net/) and be available to all Syncthing's users. To run your own relay, [install](Help/Reading.md#installation-of-packages) [syncthing-relaysrv](https://archlinux.org/packages/?name=syncthing-relaysrv) and [Start/Enable](Systemd.md#using-units) `syncthing-relaysrv.service`. Rate limiting and other options can be configured via the command line. These options can be set in the `ExecStart` directive of the service [drop-in file](Systemd.md#drop-in-files) as follows:

`/etc/systemd/system/syncthing-relaysrv.service.d/override.conf`
```
[Service]
ExecStart=
ExecStart=/usr/bin/syncthing-relaysrv -global-rate 500000 -provided-by relayprovidername
```

> **Note:** The relay listens by default to port *22067* for data and *22070* for service status (used for public statistics), they should therefore be open for TCP connections. The default ports can be respectively overridden with the `-listen` and `-status-srv` options if necessary.

> **Tip:** The traffic statistics of a particular relay are accessible by default on port 22070, e.g. <http://example.com:22070/status>

### Running a discovery server

[Global discovery](https://docs.syncthing.net/specs/globaldisco-v3.html) is used by Syncthing to find peers on the internet. Any device announces itself at startup to the discovery server which stores the device ID, IP address, port and current time. Then on request, for a given device ID, it returns the information stored in JSON format, for instance.

As an example, the request `https://discovery.syncthing.net/?device=ITZRNXE-YNROGBZ-HXTH5P7-VK5NYE5-QHRQGE2-7JQ6VNJ-KZUEDIU-5PPR5AM` returns `{"seen":"2020-02-29T14:56:08.34589801Z","addresses":["quic://212.121.228.172:22000","tcp://212.121.228.172:22000"]}` .

A list of public of [global discovery server](https://docs.syncthing.net/dev/infrastructure.html#global-discovery-servers) is provided. In addition, anyone can run a [discovery server](https://docs.syncthing.net/users/stdiscosrv.html), to run your own, [install](Help/Reading.md#installation-of-packages) the [syncthing-discosrv](https://archlinux.org/packages/?name=syncthing-discosrv) package.

The default unit file provided by the package stores data at `/var/lib/syncthing-discosrv` and appears to work fine if you don't need to customize any flags; see [list](https://docs.syncthing.net/users/stdiscosrv.html#configuring).

An example replacement unit file follows, which stores data at `/var/discosrv` instead of `/var/lib/syncthing-discosrv`. The user/group `syncthing-discosrv` needs permissions to be able to read the certificate files. You need to [edit](Systemd.md#editing-provided-units) the systemd unit file to correctly point to the certificates and to undertake any other configuration change you may want.

`syncthing-discosrv.service`
```
[Unit]
Description=Syncthing discovery server
After=network.target

[Service]
User=syncthing
Group=syncthing
ExecStart=/usr/bin/syncthing-discosrv --db-dir /var/discosrv/discosrv.db --cert /var/discosrv/cert.pem --key /var/discosrv/key.pem
Restart=on-failure
SuccessExitStatus=2

PrivateDevices=true
ProtectSystem=full
ProtectHome=true
NoNewPrivileges=true

[Install]
WantedBy=multi-user.target
```

To point the client to your discovery server, change the `Global Discovery Servers` variable under Settings to `https://yourserver:8443/` (default port) or whatever port you have reconfigured to. The variable takes a comma-separated list of discovery servers. It is possible to include multiple ones, including the default one.

If you are using self-signed certificates, the client refuses to connect unless you append the discovery server ID to its domain. The ID is printed to stdout upon launching the discovery server. Amend the *Global Discovery Servers* entry to add the ID: `https://yourserver.com:8443/?id=AAAAAAA-BBBBBBB-CCCCCCC-DDDDDDD-EEEEEEE-FFFFFFF-GGGGGGG-HHHHHHH`.

## Tips and tricks

### Stop journal spam

Syncthing can be quite noisy even while it is not doing anything. The service ExecStart can be overridden to choose a different log level than INFO. [Valid levels](https://docs.syncthing.net/users/syncthing.html) are DEBUG, INFO, WARN, and ERROR.

`/etc/systemd/system/syncthing@.service.d/nospam.conf`
```
[Service]
Environment="STLOGLEVEL=WARN"
```

> **Note:** Users upgrading from Syncthing \<2.0.0 who were following this tip may have used a previous ExecStart line below, which piped the log output through grep. The format of Syncthing's command line options changed in 2.0.0. The "serve" verb is now required, options now use the double-hyphen prefix, and the option -logflags has been removed. Due to the new --log-level option, it no longer necessary to pipe the output through grep in the custom ExecStart line.
>
> `/etc/systemd/system/syncthing@.service.d/nospam.conf`
> ```
> [Service]
> ExecStart=
> ExecStart=/bin/bash -c 'set -o pipefail; /usr/bin/syncthing -no-browser -no-restart -logflags=0 | grep -v "INFO: "'
> ```

### Run in VirtualBox

It is possible to have Syncthing connect both locally and globally within a [VirtualBox](VirtualBox.md) virtual machine (*VM*) while keeping its network adapter in the [standard NAT](https://www.virtualbox.org/manual/ch06.html#network_nat) mode (as opposed to [bridged networking](https://www.virtualbox.org/manual/ch06.html#network_bridged) attached to the host computer's adapter).

To enable this mode, Syncthing should listen to a port in the VM different from the listening port already used by the host. For example, if the default 22000 port is used by the host, one could use 22001 in the VM. The listening port in the VM can be changed through Syncthing's [Sync Protocol Listen Addresses](https://docs.syncthing.net/users/config.html#listen-addresses) to `tcp://:22001` in the GUI *Settings*.

The 22001/TCP port of the host must be forwarded to the guest in this configuration. This can be done with the following command:

```
$ VBoxManage modifyvm myvmname --natpf1 "syncthing,tcp,,22001,,22001"
```

In this setup, relaying should not be necessary: local devices can connect to the VM on port 22001 while global devices are accessible as long as they have themselves an open port.

> **Note:** local discovery in this setup is limited because the discovery listening port 21027 is already used by the host. The guest is therefore not able to build a table of local announcements though it can still broadcast to the local network via the VM NAT and announce itself. The steps described above allow to run a functioning server in the default NAT configuration but bridged networking is recommended for an optimal setup.

### Running through a proxy

Syncthing can be run through a proxy to enable use behind a corporate firewall or tunneling via SSH. According to the [using proxies](https://docs.syncthing.net/users/proxying.html) documentation it is necessary to set the `all_proxy` environment variable, and it must indicate a *socks5* proxy type.

- If the service is run from a script or from the command line, you must set the variables beforehand as follows:

```
export all_proxy="socks5://proxy_address:proxy_port"
export no_proxy="127.0.0.1"
```

- If it is run as a service, you must define the variables in the service configuration as follows:

`/etc/systemd/system/syncthing@myusername.service.d/override.conf`
```
[Service]
Environment="all_proxy=socks5://proxy_address:proxy_port"
Environment="no_proxy=127.0.0.1"
```

You must then do a [daemon-reload](Help/Reading.md#control-of-systemd-units) and [restart](Help/Reading.md#control-of-systemd-units) the `syncthing@myusername.service`.

This file can be [edited](Systemd.md#editing-provided-units) using [systemd](Systemd.md) on the `syncthing@myusername.service` according to the [systemd#Editing provided units](Systemd.md#editing-provided-units) section.

### Syncthing FUSE

[SyncthingFUSE](https://github.com/burkemw3/syncthingfuse) is a [FUSE](FUSE.md) driver which provides access to a syncthing share without actually syncing it to local storage. When you open a file, the contents are served from a local cache, if possible. If the contents are not in the cache, SyncthingFUSE asks peers for the contents and adds them to the cache. The local cache will not grow larger than a fixed size, though. If no peers are currently available for the file, opening it will fail.

## Troubleshooting

### Database issue

Occasionally, Syncthing may be impacted by database issues. A common symptom of this is when "Out of Sync Items" is reported by the client but never resolved, even after disconnecting devices and restarting Syncthing. To force a rescan of files and resync of the database the next time Syncthing is started, use the following command:

```
$ syncthing debug reset-database
```

### Read-only file system error, even when run as root

If Syncthing complains that there is a read-only file system, although the user (e.g. root) has write permissions, check the template unit's definition:

```
$ systemctl cat syncthing@.service
```

Within the `[Service]` section, there may be a `ProtectSystem` directive set to `full`, which makes `/usr` and `/etc` read-only for Syncthing. (See [systemd.exec(5) § SANDBOXING](https://man.archlinux.org/man/systemd.exec.5#SANDBOXING) for more information on this directive.)

To fix the error, add a `ReadWritePaths` directive listing the directory that Syncthing writes backups to, for example using a [drop-in file](Systemd.md#drop-in-files).

### Others

See [Debugging Syncthing](https://docs.syncthing.net/dev/debugging.html).

## See also

- [List of Syncthing integrations](https://github.com/avidseeker/awesome-syncthing)
