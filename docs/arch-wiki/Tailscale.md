---
title: "Tailscale"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Tailscale"
license: "GFDL-1.3-or-later"
categories: ["Virtual Private Network"]
revision: 886339
updated: "2026-09-27"
---

# Tailscale

**Related articles**

- [Netbird](Netbird.md)
- [WireGuard](WireGuard.md)

Tailscale builds on top of [WireGuard](WireGuard.md) and provides OAuth2 (SSO), OpenID, and SAML authentication for peers to build a mesh network. It is cross-platform, has ACL settings and internal DNS.

It is designed to provide an easy-to-use mesh network, and to manage akin security, like encryption keys for wireguard. Familiarising with its [related](https://tailscale.com/docs/manage) concepts is essential to using it.

## Installation

[Install](Help/Reading.md#installation-of-packages) [tailscale](https://archlinux.org/packages/?name=tailscale).

It is also possible to run tailscale as a [Docker](Docker.md) container. This way, one can run multiple exit nodes on a single machine, each with its own tailnet. See [#Running as a Docker container](Tailscale.md#running-as-a-docker-container) for instructions.

## Usage

To use *tailscale*, [enable/start](Help/Reading.md#control-of-systemd-units) `tailscaled.service` and run the server as follows:

```
# tailscale up
```

You can authenticate a headless machine by specifying the [auth key](https://tailscale.com/kb/1085/auth-keys/):

```
# tailscale up --authkey=tskey-KEY
```

> **Note:** By default tailscale will send [logs to their servers for central storage](https://tailscale.com/kb/1011/log-mesh-traffic#centralized-log-management). You may want to opt out with one of the following steps:
> - Edit `/etc/default/tailscaled` to include `TS_NO_LOGS_NO_SUPPORT=true`
> - Edit `/etc/default/tailscaled` and add `--no-logs-no-support` to `FLAGS`
>
> If you opt out of centralized logging, Tailscale may not be able to provide technical support.

### System tray application

> **Note:** This feature is currently in beta.

Introduced with v1.88, tailscale ships with the systray application. To launch the systray run:

```
$ tailscale systray
```

To run the systray at startup, either as a systemd user service:

```
$ tailscale configure systray --enable-startup=systemd
```

or using a freedesktop autostart file:

```
$ tailscale configure systray --enable-startup=freedesktop
```

More information is available at [tailscale's official documentation](https://tailscale.com/docs/features/client/linux-systray).

### Third-party clients

- **KTailctl** — GUI to monitor and manage Tailscale.
  <https://github.com/f-koehler/KTailctl> || [ktailctl](https://aur.archlinux.org/packages/ktailctl/) (AUR)

- **trayscale** — An unofficial GUI wrapper for the Tailscale CLI client.
  <https://github.com/DeedleFake/trayscale> || [trayscale](https://aur.archlinux.org/packages/trayscale/) (AUR)

- **tailscaledesktop** — Unnofficial Tailscale desktop application.
  <https://gitlab.com/tailscaledesktop/application> || [tailscaledesktop](https://aur.archlinux.org/packages/tailscaledesktop/) (AUR)

- **tailscale-systray-git** — Linux port of tailscale system tray menu.
  <https://github.com/mattn/tailscale-systray> || [tailscale-systray-git](https://aur.archlinux.org/packages/tailscale-systray-git/) (AUR)

## Advanced usage

### Using a custom Control Server

Using a custom control server like [headscale](https://github.com/juanfont/headscale) is possible.

> **Warning:** When using a custom control server like Headscale, the server has full authority over node key distribution. Because Tailscale does not support WireGuard [pre-shared keys](https://www.wireguard.com/papers/wireguard.pdf#subsection.5.2), and as of May 2026 Headscale does not support [tailnet lock](https://tailscale.com/blog/tailnet-lock/), a compromised control server or VPS provider can maliciously inject unauthorized nodes into your tailnet. See [PSKs and tailscale](https://tailscale.com/docs/concepts/post-quantum-cryptography#pqc-and-tailscale) and [headscale issue #1307](https://github.com/juanfont/headscale/issues/1307) for details.

To login run

```
# tailscale up --login-server https://example.com
```

On headless systems a non-interactive login using a token is possible.

```
# tailscale up --login-server https://example.com --authkey your_auth_key
```

You may create user and auth-key using following commands after [starting](Help/Reading.md#control-of-systemd-units) `headscale.service`:

```
# headscale users create USER -e email@example.com
# headscale users list
# headscale preauthkeys create -u <ID> --reusable
```

#### Share nodes between users

Create file with policy:

```
{
 "tagOwners": {
   "tag:shared": ["user1@"]
 },
 "groups": {
   "group:all": ["user1@", "user2@", "user3@"]
 },
 "acls": [
   {
     "action": "accept",
     "src": ["group:all"],
     "dst": ["tag:shared:*"]
   }
 ]
}
```

Point this file in config.yaml:

```
policy:
 mode: file
 path: "/etc/headscale/policy.json"
```

Advertise tag:

```
 tailscale up --advertise-tags=tag:shared --login-server=https://headscale.localdomain/
```

#### Integration with nextcloud or another OIDC provider

Install [nextcloud-app-oidc](https://aur.archlinux.org/packages/nextcloud-app-oidc/) (AUR) and create client key, use <https://headscale.localdomain/oidc/callback> as redirection uri.

Add following snippet into config.yaml:

```
oidc:
 issuer: "https://cloud.example.com"
 client_id: "<client-id>"
 client_secret: "<client-secret>"
 scope: ["openid", "profile", "email"]
 user_map:
   name: "preferred_username"
   email: "email"
```

### Running as a Docker container

Follow [this guide](https://hub.docker.com/r/tailscale/tailscale) for a general idea of how to run tailscale as a docker container.

#### As an exit node

In order to be able to use a tailscale instance running as a docker container as an exit node, we need to use a smaller MTU for the container's network. This is due to an [MTU-related issue](https://github.com/tailscale/tailscale/issues/3877).

If you do not have one already, create a custom network:

```
# docker network create --opt com.docket.network.driver.mtu=1280 my_custom_network
```

Then, use that network for the container instance:

```
# docker run --detach --name=my_tailscale_container --network=my_custom_network --volume /var/lib/tailscale-exitnode-1:/var/lib/tailscale --env TS_STATE_DIR=/var/lib/tailscale --env TS_USERSPACE=1 --env TS_AUTHKEY=tskey-auth-XXX --env TS_EXTRA_ARGS='--advertise-exit-node' tailscale/tailscale
```

Note that:

- By default, docker will create a network of type `bridge`, so no need to specify it here.
- Use an auth key to authenticate the node. Authenticating with the regular SSO method usually takes too long, and the process may time out before initial authentication is successful.
- Define `TS_USERSPACE=1` so that the container does not need elevated permissions (`CAP_NET_ADMIN` and `CAP_NET_RAW`).
- Bind mount an unused directory on the host (`/var/lib/tailscale-exitnode-1`) to `/var/lib/tailscale` inside the container, and also define `TS_STATE_DIR=/var/lib/tailscale`, so that tailscale will use a persistent state file. Without these, the exit node will use volatile memory to keep state, and thus get a new ID and tailnet IP address [every time the container is restarted](https://github.com/tailscale/tailscale/issues/7119).

## Tips and tricks

### Using with NetworkManager

If you use [NetworkManager](NetworkManager.md), you may notice connection issues with other devices within your tailnet. This is due to a management conflict that is happening between NetworkManager and tailscaled.

To clear this up, we need NetworkManager to unmanage the tailscale network devices (e.g. `tailscale0`).

To do so, simply create a config like `/etc/NetworkManager/conf.d/99-tailscale.conf` with the contents of:

```
[keyfile]
unmanaged-devices=interface-name:tailscale0
```

Then [restart](Help/Reading.md#control-of-systemd-units) `NetworkManager.service` and `tailscaled.service`.

You may also need to cycle tailscale:

```
# tailscale down
# tailscale up
```

After this, you should be able to `ping` other devices on your tailnet.

### Magic DNS

Tailscale expects system with working [systemd-resolved](Systemd-resolved.md) to set up DNS server and search suffixes from tailnet configuration, otherwise it [tries to overwrite](https://tailscale.com/blog/sisyphean-dns-client-linux) `/etc/resolv.conf`.

### Security Hardening

Tailscale can be made to run in its own user and with just the capabilities it needs to operate. See the [official knowledge base article](https://tailscale.com/kb/1279/security-node-hardening#suggested-hardening-configuration-based-on-systemd) for detail.

### VPN compatibility

> **The factual accuracy of this article or section is disputed.** **Reason:** Apart from style fixes, the preconditions when this work-around can be useful need to be made clear. [tailscale](https://tailscale.com/docs/reference/faq/other-vpns) recommends other setups, another practical user [example](https://dev.to/frdmp/using-tailscale-and-protonvpn-side-by-side-on-linux-i3j) uses fwmark to distinguish the traffic, which should be its primary intent. (Discuss in [Talk:Tailscale](https://wiki.archlinux.org/title/Talk:Tailscale))

Some VPN clients use packet marks (*fwmarks*) to identify and exclude traffic from their routing rules. Tailscale marks its packets with fwmark \`524288\` (\`0x80000\`).

To avoid routing conflicts, configure the VPN client to recognize and exclude packets marked by Tailscale. For example, with Proton VPN:

\<syntaxhighlight lang="bash"> export PROTON_VPN_FWMARK=524288 protonvpn \</syntaxhighlight>

This instructs Proton VPN to use the same fwmark as Tailscale, allowing Tailscale traffic to bypass Proton VPN routing and preventing interference between the two VPNs.

### Using without sudo

Tailscale commands which normally require `root` user permissions or `sudo` to be used can instead be run as an unprivileged user if they are added as an operator to tailscale. This can be done with:

```
# tailscale set --operator=$USER
```

After doing so, commands which would normally require root privileges can be run by `$USER`, like:

```
$ tailscale up
```

## Troubleshooting

### Tailscale crash on launch

After starting `tailscaled.service`, it may crash and get stuck on a restart loop. This may be due to the absence of the *tun* kernel module. To verify that this is indeed the case, view the logs of `tailscaled.service` via *systemd*

```
# systemctl status tailscaled.service
```

Or, run the binary as root in your terminal

```
# /usr/sbin/tailscaled
```

The following, or similar error may appear in *systemctl status* or by running the binary:

```
...is CONFIG_TUN enabled in your kernel? modprobe tun failed with: modprobe: FATAL: Module tun not found in directory /lib/modules/5.17.4-arch1-1 kernel/drivers/net/tun.ko found on disk, but not for current kernel; are you in middle of a system update and haven't rebooted? found: /lib/modules/5.17.8-arch1-1/kernel/drivers/net/tun.ko.zst wgengine.NewUserspaceEngine(tun "tailscale0") error: tstun.New("tailscale0"): no such device
```

If so, simply reboot your system and observe if `tailscaled.service` is active instead of loaded with *systemctl status*.

## See also

- <https://tailscale.com/>
- <https://github.com/juanfont/headscale>
