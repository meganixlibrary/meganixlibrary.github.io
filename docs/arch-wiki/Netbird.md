---
title: "Netbird"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Netbird"
license: "GFDL-1.3-or-later"
categories: ["Virtual Private Network"]
revision: 877440
updated: "2026-05-31"
---

# Netbird

**Related articles**

- [Tailscale](Tailscale.md)
- [WireGuard](WireGuard.md)

NetBird is an open-source VPN management platform built on top of [WireGuard](WireGuard.md) making it easy to create secure private networks for your organization or home. It is very similar to [Tailscale](Tailscale.md), and has very similar features.

Netbird can be [self-hosted](https://docs.netbird.io/selfhosted/selfhosted-guide).

## Initial network setup

[Sign up](https://app.netbird.io/) for an account, and then install netbird on each of your devices. By signing up for an account, a virtual network will be created automatically.

## Installation

[Install](Help/Reading.md#installation-of-packages) [netbird](https://aur.archlinux.org/packages/netbird/) (AUR).

[Official](https://docs.netbird.io/get-started/install/docker) rootless and rootful [Docker](Docker.md) containers are also available.

## Join the network

The netbird service is installed as a template unit. Create a default instance by [starting/enabling](Help/Reading.md#control-of-systemd-units) `netbird@main.service`, then join the network:

```
# netbird up
```

If communication with the management server is successful, it will print a URL. Open it in a browser and sign in with your account credentials if needed. Follow the prompt on the browser, after which a success message will be printed on the console.

> **Note:** Sometimes the netbird CLI will fail to connect to the netbird daemon, or fail to connect to the management server. In that case, just retry the command until it works.

Just like [Tailscale](Tailscale.md), it is possible to use a [setup key](https://netbird.io/docs/overview/setup-keys) to add a node:

```
# netbird up --setup-key 2CA35F84-3D54-4997-884D-FE72864ACFD7
```

### Secure the connection with a pre-shared key

Netbird supports [WireGuard](WireGuard.md) [pre-shared keys](https://www.wireguard.com/papers/wireguard.pdf#subsection.5.2), which add an extra layer of symmetric encryption to defend peer-to-peer traffic against a compromised or malicious management server.

> **Note:** All peers wishing to communicate with each other must use the exact same pre-shared key.

To connect a node using a pre-shared key, generate it using [OpenSSL](OpenSSL.md) and pass it directly to the `up` command:

```
# netbird up --preshared-key "$(openssl rand -base64 32)"
```

## Troubleshooting

### Network inaccessible

One possible cause is conflict with [Tailscale](Tailscale.md). By default, the Tailscale service will create firewall entries to filter traffic within the virtual network. All traffic originating from Tailscale's subnet must come from Tailscale's network interface. However, Tailscale and Netbird both use the same `100.64.0.0/10` subnet, thus Tailscale traffic will work fine, but Netbird traffic will be completely blocked.

This is the offending rule:

```
-A ts-input -s 100.64.0.0/10 ! -i tailscale0 -j DROP
```

Removing this rule on all affected nodes resolves the issue. However, this is not a permanent solution. Instead, disable the iptables rules entirely:

```
# tailscale up --netfilter-mode off
```

A better solution would be to use different subnets for Tailscale and Netbird, but at the moment they are not supported:

- <https://github.com/tailscale/tailscale/issues/183>
- <https://github.com/netbirdio/netbird/issues/446>

### DNS and routing issues with systemd-networkd

When using [systemd-networkd](Systemd-networkd.md), NetBird's policy routing rules may be removed during DHCP renewals, sleep/wake cycles, or network reconfigurations. This causes DNS forwarding through the VPN tunnel to fail.

The root cause is `ManageForeignRoutingPolicyRules=yes` (the default), which makes systemd-networkd remove routing policy rules it did not create.

> **Note:** The official NetBird installer script automatically creates this configuration file, but the [netbird](https://aur.archlinux.org/packages/netbird/) (AUR) package does not.

Create `/etc/systemd/networkd.conf.d/99-netbird.conf`:

`/etc/systemd/networkd.conf.d/99-netbird.conf`
```
[Network]
ManageForeignRoutes=no
ManageForeignRoutingPolicyRules=no
```

Then [restart](Help/Reading.md#control-of-systemd-units) `systemd-networkd.service`.

See [netbird issue #4578](https://github.com/netbirdio/netbird/issues/4578) for more details.
