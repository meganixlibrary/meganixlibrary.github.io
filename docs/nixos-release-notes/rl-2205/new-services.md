---
title: "Release 22.05 (“Quokka”, 2022.05/30): New Services"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-22.05-new-services"
license: "MIT"
part_of: "rl-2205.md"
---

# Release 22.05 (“Quokka”, 2022.05/30): New Services

- [1password](https://1password.com/), command-lines and graphic interface for 1Password. Available as [programs.\_1password](../../nixos-options/programs/_1password.md#programs_1passwordenable) and [programs.\_1password-gui](../../nixos-options/programs/_1password.md#programs_1passwordenable).

- [aesmd](https://github.com/intel/linux-sgx#install-the-intelr-sgx-psw), the Intel SGX Architectural Enclave Service Manager. Available as [services.aesmd](../../nixos-options/services/aesmd.md#servicesaesmdenable).

- [agate](https://github.com/mbrubeck/agate), a very simple server for the Gemini hypertext protocol. Available as [services.agate](../../nixos-options/services/agate.md#servicesagateenable).

- [apfs](https://github.com/linux-apfs/linux-apfs-rw), a kernel module for mounting the Apple File System (APFS).

- [argonone](https://gitlab.com/DarkElvenAngel/argononed), a replacement daemon for the Raspberry Pi Argon One power button and cooler. Available at [services.hardware.argonone](../../nixos-options/services/hardware.md#serviceshardwareargononeenable).

- [ArchiSteamFarm](https://github.com/JustArchiNET/ArchiSteamFarm), a C# application with primary purpose of idling Steam cards from multiple accounts simultaneously. Available as [services.archisteamfarm](../../nixos-options/services/archisteamfarm.md#servicesarchisteamfarmenable).

- [BaGet](https://loic-sharma.github.io/BaGet/), a lightweight NuGet and symbol server. Available at services.baget.

- [bird-lg](https://github.com/xddxdd/bird-lg-go), a BGP looking glass for Bird Routing. Available as [services.bird-lg](../../nixos-options/services/bird-lg.md#servicesbird-lgpackage).

- [blocky](https://0xerr0r.github.io/blocky/), fast and lightweight DNS proxy as ad-blocker for local network with many features. Available as [services.blocky](../../nixos-options/services/blocky.md#servicesblockyenable).

- [cloudflare-dyndns](https://github.com/kissgyorgy/cloudflare-dyndns), CloudFlare Dynamic DNS client. Available as [services.cloudflare-dyndns](../../nixos-options/services/cloudflare-dyndns.md#servicescloudflare-dyndnsenable).

- [Corosync](https://corosync.github.io/corosync/) and [Pacemaker](https://clusterlabs.org/pacemaker/), A open-source high availability resource manager. Available as [services.corosync](../../nixos-options/services/corosync.md#servicescorosyncenable) and [services.pacemaker](../../nixos-options/services/pacemaker.md#servicespacemakerenable).

- [create_ap](https://github.com/lakinduakash/linux-wifi-hotspot), a module for creating wifi hotspots using the program linux-wifi-hotspot. Available as [services.create_ap](../../nixos-options/services/create_ap.md#servicescreate_apenable).

- [Envoy](https://www.envoyproxy.io/), a high-performance reverse proxy. Available as [services.envoy](../../nixos-options/services/envoy.md#servicesenvoyenable).

- [ergochat](https://ergo.chat), a modern IRC with IRCv3 features. Available as [services.ergochat](../../nixos-options/services/ergochat.md#servicesergochatenable).

- [ethercalc](https://github.com/audreyt/ethercalc), an online collaborative spreadsheet. Available as `services.ethercalc`.

- [filebeat](https://www.elastic.co/guide/en/beats/filebeat/current/filebeat-overview.html), a lightweight shipper for forwarding and centralizing log data. Available as [services.filebeat](../../nixos-options/services/filebeat.md#servicesfilebeatenable).

- [FRRouting](https://frrouting.org/), a popular suite of Internet routing protocol daemons (BGP, BFD, OSPF, IS-IS, VRRP and others). Available as [services.frr](../../nixos-options/services/frr.md#servicesfrrbabeldenable).

- [Grafana Mimir](https://grafana.com/oss/mimir/), an open source, horizontally scalable, highly available, multi-tenant, long-term storage for Prometheus. Available as [services.mimir](../../nixos-options/services/mimir.md#servicesmimirenable).

- [Haste](https://hastebin.com/about.md), a pastebin written in node.js. Available as `services.haste`.

- [headscale](https://github.com/juanfont/headscale), an Open Source implementation of the [Tailscale](https://tailscale.io) Control Server. Available as [services.headscale](../../nixos-options/services/headscale.md#servicesheadscaleenable).

- [heisenbridge](https://github.com/hifi/heisenbridge), a bouncer-style Matrix IRC bridge. Available as [services.heisenbridge](../../nixos-options/services/heisenbridge.md#servicesheisenbridgeenable).

- [https-dns-proxy](https://github.com/aarond10/https_dns_proxy), DNS to DNS over HTTPS (DoH) proxy. Available as [services.https-dns-proxy](../../nixos-options/services/https-dns-proxy.md#serviceshttps-dns-proxyenable).

- [input-remapper](https://github.com/sezanzeb/input-remapper), an easy to use tool to change the mapping of your input device buttons. Available at [services.input-remapper](../../nixos-options/services/input-remapper.md#servicesinput-remapperenable).

- [InvoicePlane](https://invoiceplane.com), web application for managing and creating invoices. Available at [services.invoiceplane](../../nixos-options/services/invoiceplane.md#servicesinvoiceplanesitesnameenable).

- [k3b](https://userbase.kde.org/K3b), the KDE disk burning application. Available as [programs.k3b](../../nixos-options/programs/k3b.md#programsk3benable).

- [K40-Whisperer](https://www.scorchworks.com/K40whisperer/k40whisperer.html), a program to control cheap Chinese laser cutters. Available as [programs.k40-whisperer.enable](../../nixos-options/programs/k40-whisperer.md#programsk40-whispererenable). Users must add themselves to the `k40` group to be able to access the device.

- [kanidm](https://kanidm.github.io/kanidm/stable/), an identity management server written in Rust. Available as [services.kanidm](../../nixos-options/services/kanidm.md#serviceskanidmserverenable) (renamed to `services.kanidm.server.enable` in 26.05).

- [Maddy](https://maddy.email/), a free an open source mail server. Available as [services.maddy](../../nixos-options/services/maddy.md#servicesmaddyenable).

- [matrix-conduit](https://conduit.rs/), a simple, fast and reliable chat server powered by matrix. Available as [services.matrix-conduit](../../nixos-options/services/matrix-conduit.md#servicesmatrix-conduitenable).

- [Moosefs](https://moosefs.com), fault tolerant petabyte distributed file system. Available as [moosefs](../../nixos-options/services/moosefs.md#servicesmoosefsmasterenable).

- [mozillavpn](https://github.com/mozilla-mobile/mozilla-vpn-client), the client for the [Mozilla VPN](https://vpn.mozilla.org/) service. Available as [services.mozillavpn](../../nixos-options/services/mozillavpn.md#servicesmozillavpnenable).

- [mtr-exporter](https://github.com/mgumz/mtr-exporter), a Prometheus exporter for mtr metrics. Available as [services.mtr-exporter](../../nixos-options/services/mtr-exporter.md#servicesmtr-exporterenable).

- [nbd](https://nbd.sourceforge.io/), a Network Block Device server. Available as [services.nbd](../../nixos-options/services/nbd.md#servicesnbdserverenable).

- [netbox](https://github.com/netbox-community/netbox), infrastructure resource modeling (IRM) tool. Available as [services.netbox](../../nixos-options/services/netbox.md#servicesnetboxenable).

- [nethoscope](https://github.com/vvilhonen/nethoscope), listen to your network traffic. Available as [programs.nethoscope](../../nixos-options/programs/nethoscope.md#programsnethoscopeenable).

- [nifi](https://nifi.apache.org), an easy to use, powerful, and reliable system to process and distribute data. Available as [services.nifi](../../nixos-options/services/nifi.md#servicesnifienable).

- [nix-ld](https://github.com/Mic92/nix-ld), Run unpatched dynamic binaries on NixOS. Available as [programs.nix-ld](../../nixos-options/programs/nix-ld.md#programsnix-ldenable).

- [NNCP](http://www.nncpgo.org), NNCP (Node to Node copy) utilities and configuration, Available as [programs.nncp](../../nixos-options/programs/nncp.md#programsnncpenable).

- [pgadmin4](https://github.com/postgres/pgadmin4), an admin interface for the PostgreSQL database. Available at [services.pgadmin](../../nixos-options/services/pgadmin.md#servicespgadminenable).

- [PowerDNS-Admin](https://github.com/ngoduykhanh/PowerDNS-Admin), a web interface for the PowerDNS server. Available at [services.powerdns-admin](../../nixos-options/services/powerdns-admin.md#servicespowerdns-adminenable).

- [prometheus-pve-exporter](https://github.com/prometheus-pve/prometheus-pve-exporter), a tool that exposes information from the Proxmox VE API for use by Prometheus. Available as [services.prometheus.exporters.pve](../../nixos-options/services/prometheus/exporters/pve.md#servicesprometheusexporterspveenable).

- [prosody-filer](https://github.com/ThomasLeister/prosody-filer), a server for handling XMPP HTTP Upload requests. Available at `services.prosody-filer`.

- [Public Inbox](https://public-inbox.org), an "archives first" approach to mailing lists. Available as [services.public-inbox](../../nixos-options/services/public-inbox.md#servicespublic-inboxenable).

- [r53-ddns](https://github.com/fleaz/r53-ddns), a small tool to run your own DDNS service via AWS Route53. Available as [services.r53-ddns](../../nixos-options/services/r53-ddns.md#servicesr53-ddnsenable).

- [rmfakecloud](https://ddvk.github.io/rmfakecloud/), a clone of the cloud sync the remarkable tablet. Available as [services.rmfakecloud](../../nixos-options/services/rmfakecloud.md#servicesrmfakecloudenable).

- [rootless Docker](https://docs.docker.com/engine/security/rootless/), a `systemd --user` Docker service which runs without root permissions. Available as [virtualisation.docker.rootless.enable](../../nixos-options/virtualisation/docker.md#virtualisationdockerrootlessenable).

- [rstudio-server](https://www.rstudio.com/products/rstudio/#rstudio-server), a browser-based version of the RStudio IDE for the R programming language. Available as [services.rstudio-server](../../nixos-options/services/rstudio-server.md#servicesrstudio-serverenable).

- [mediamtx](https://github.com/aler9/mediamtx), ready-to-use RTSP / RTMP / HLS server and proxy that allows to read, publish and proxy video and audio streams. Available as [services.mediamtx](../../nixos-options/services/mediamtx.md#servicesmediamtxenable).

- [Snipe-IT](https://snipeitapp.com), a free open source IT asset/license management system. Available as [services.snipe-it](../../nixos-options/services/snipe-it.md#servicessnipe-itenable).

- [snowflake-proxy](https://snowflake.torproject.org/), a system to defeat internet censorship. Available as [services.snowflake-proxy](../../nixos-options/services/snowflake-proxy.md#servicessnowflake-proxyenable).

- [sslmate-agent](https://sslmate.com/), a daemon for managing SSL/TLS certificates on a server. Available as [services.sslmate-agent](../../nixos-options/services/sslmate-agent.md#servicessslmate-agentenable).

- [starship](https://starship.rs), a minimal, blazing-fast, and infinitely customizable prompt for any shell. Available at [programs.startship](../../nixos-options/programs/starship.md#programsstarshipenable).

- [systembus-notify](https://github.com/rfjakob/systembus-notify), allow system level notifications to reach the users. Available as [services.systembus-notify](../../nixos-options/services/systembus-notify.md#servicessystembus-notifyenable). Please keep in mind that this service should only be enabled on machines with fully trusted users, as any local user is able to DoS user sessions by spamming notifications.

- [teleport](https://goteleport.com), allows engineers and security professionals to unify access for SSH servers, Kubernetes clusters, web applications, and databases across all environments. Available at [services.teleport](../../nixos-options/services/teleport.md#servicesteleportenable).

- [tetrd](https://tetrd.app), share your internet connection from your device to your PC and vice versa through a USB cable. Available at [services.tetrd](../../nixos-options/services/tetrd.md#servicestetrdenable).

- [uptermd](https://upterm.dev), an open-source solution for sharing terminal sessions instantly over the public internet via secure tunnels. Available at [services.uptermd](../../nixos-options/services/uptermd.md#servicesuptermdenable).

- [usbrelayd](https://github.com/darrylb123/usbrelay), an USB Relay MQTT daemon. Available as [services.usbrelayd](../../nixos-options/services/usbrelayd.md#servicesusbrelaydenable).

- [webdav-server-rs](https://github.com/miquels/webdav-server-rs), Webdav server in rust. Available as [services.webdav-server-rs](../../nixos-options/services/webdav-server-rs.md#serviceswebdav-server-rsenable).

- [wg-netmanager](https://github.com/gin66/wg_netmanager), the Wireguard network manager. Available as [services.wg-netmanager](../../nixos-options/services/wg-netmanager.md#serviceswg-netmanagerenable).

- [Zammad](https://zammad.org/), a web-based, open source user support/ticketing solution. Available as [services.zammad](../../nixos-options/services/zammad.md#serviceszammadenable).
