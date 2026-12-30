---
title: "Release 23.05 (“Stoat”, 2023.05/31): New Services"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-23.05-new-services"
license: "MIT"
part_of: "rl-2305.md"
---

# Release 23.05 (“Stoat”, 2023.05/31): New Services

- [Akkoma](https://akkoma.social), an ActivityPub microblogging server. Available as [services.akkoma](../../nixos-options/services/akkoma.md#servicesakkomaenable).

- [alertmanager-irc-relay](https://github.com/google/alertmanager-irc-relay), a Prometheus Alertmanager IRC Relay. Available as [services.prometheus.alertmanagerIrcRelay](../../nixos-options/services/prometheus.md#servicesprometheusalertmanagerircrelayenable).

- [alice-lg](https://github.com/alice-lg/alice-lg), a looking-glass for BGP sessions. Available as [services.alice-lg](../../nixos-options/services/alice-lg.md#servicesalice-lgenable).

- [atuin](https://github.com/ellie/atuin), a sync server for shell history. Available as [services.atuin](../../nixos-options/services/atuin.md#servicesatuinenable).

- [authelia](https://www.authelia.com/), an open-source authentication and authorization server. Available as `services.authelia`.

- [birdwatcher](https://github.com/alice-lg/birdwatcher), a small HTTP server meant to provide an API defined by Barry O'Donovan's birds-eye to the BIRD internet routing daemon. Available as [services.birdwatcher](../../nixos-options/services/birdwatcher.md#servicesbirdwatcherenable).

- [blesh](https://github.com/akinomyoga/ble.sh), a line editor written in pure bash. Available as [programs.bash.blesh](../../nixos-options/programs/bash.md#programsbashbleshenable).

- [Budgie Desktop](https://github.com/BuddiesOfBudgie/budgie-desktop), a familiar, modern desktop environment. Available as `services.xserver.desktopManager.budgie`.

- [clash-verge](https://github.com/zzzgydi/clash-verge), a Clash GUI based on tauri. Available as [programs.clash-verge](../../nixos-options/programs/clash-verge.md#programsclash-vergeenable).

- [Cloudlog](https://www.magicbug.co.uk/cloudlog/), a web-based Amateur Radio logging application. Available as [services.cloudlog](../../nixos-options/services/cloudlog.md#servicescloudlogenable).

- [consul-template](https://github.com/hashicorp/consul-template/), a template renderer, notifier, and supervisor for HashiCorp Consul and Vault data. Available as [services.consul-template](../../nixos-options/services/consul-template.md#servicesconsul-templateinstances).

- [cups-pdf-to-pdf](https://github.com/alexivkin/CUPS-PDF-to-PDF), a PDF-generating CUPS backend based on [cups-pdf](https://www.cups-pdf.de/). Available as [services.printing.cups-pdf](../../nixos-options/services/printing.md#servicesprintingcups-pdfenable).

- [Deepin Desktop Environment](https://github.com/linuxdeepin/dde), an elegant, easy to use and reliable desktop environment. Available as `services.xserver.desktopManager.deepin`.

- [esphome](https://esphome.io), a dashboard to configure ESP8266/ESP32 devices for use with Home Automation systems. Available as [services.esphome](../../nixos-options/services/esphome.md#servicesesphomeenable).

- [frigate](https://frigate.video), an open source NVR built around real-time AI object detection. Available as [services.frigate](../../nixos-options/services/frigate.md#servicesfrigateenable).

- [fzf](https://github.com/junegunn/fzf), a command line fuzzyfinder. Available as [programs.fzf](../../nixos-options/programs/fzf.md#programsfzffuzzycompletion).

- [gemstash](https://github.com/rubygems/gemstash), a RubyGems.org cache and private gem server. Available as [services.gemstash](../../nixos-options/services/gemstash.md#servicesgemstashenable).

- [gitea-actions-runner](https://gitea.com/gitea/act_runner), a CI runner for Gitea/Forgejo Actions. Available as [services.gitea-actions-runner](../../nixos-options/services/gitea-actions-runner.md#servicesgitea-actions-runnerinstances).

- [evdevremapkeys](https://github.com/philipl/evdevremapkeys), a daemon to remap key events. Available as [services.evdevremapkeys](../../nixos-options/services/evdevremapkeys.md#servicesevdevremapkeysenable).

- [gmediarender](https://github.com/hzeller/gmrender-resurrect), a simple, headless UPnP/DLNA renderer. Available as [services.gmediarender](../../nixos-options/services/gmediarender.md#servicesgmediarenderenable).

- [go2rtc](https://github.com/AlexxIT/go2rtc), a camera streaming application with support for RTSP, WebRTC, HomeKit, FFMPEG, RTMP and other protocols. Available as [services.go2rtc](../../nixos-options/services/go2rtc.md#servicesgo2rtcenable).

- [goeland](https://github.com/slurdge/goeland), an alternative to rss2email written in Golang with many filters. Available as [services.goeland](../../nixos-options/services/goeland.md#servicesgoelandenable).

- [gonic](https://github.com/sentriz/gonic), a Subsonic music streaming server. Available as [services.gonic](../../nixos-options/services/gonic.md#servicesgonicenable).

- [hardware.ipu6](../../nixos-options/hardware/ipu6.md#hardwareipu6enable), drivers for IPU6 based webcams on Intel Tiger Lake and Alder Lake.

- [harmonia](https://github.com/nix-community/harmonia/), a Nix binary cache implemented in Rust using [libnixstore](https://docs.rs/libnixstore/latest/libnixstore/). Available as `services.harmonia`.

- [hyprland](https://github.com/hyprwm/hyprland), a dynamic tiling Wayland compositor that doesn't sacrifice on its looks. Available as [programs.hyprland](../../nixos-options/programs/hyprland.md#programshyprlandenable).

- [imaginary](https://github.com/h2non/imaginary), a microservice for high-level image processing that Nextcloud can use to generate previews. Available as [services.imaginary](../../nixos-options/services/imaginary.md#servicesimaginaryenable).

- [ivpn](https://www.ivpn.net/), a secure, private VPN with fast WireGuard connections. Available as [services.ivpn](../../nixos-options/services/ivpn.md#servicesivpnenable).

- [vmalert](https://victoriametrics.com/), an alerting engine for VictoriaMetrics. Available as [services.vmalert.instances](../../nixos-options/services/vmalert.md#servicesvmalertinstancesnameenable).

- [jellyseerr](https://github.com/Fallenbagel/jellyseerr), a web-based requests manager for Jellyfin, forked from Overseerr. Available as `services.jellyseerr`.

- [kavita](https://kavitareader.com), a self-hosted digital library. Available as [services.kavita](../../nixos-options/services/kavita.md#serviceskavitaenable).

- [keyd](https://github.com/rvaiya/keyd), a key remapping daemon for Linux. Available as [services.keyd](../../nixos-options/services/keyd.md#serviceskeydenable).

- [lldap](https://github.com/lldap/lldap), a lightweight authentication server that provides an opinionated, simplified LDAP interface for authentication. Available as [services.lldap](../../nixos-options/services/lldap.md#serviceslldapenable).

- [minipro](https://gitlab.com/DavidGriffith/minipro/), an open source program for controlling the MiniPRO TL866xx series of chip programmers. Available as [programs.minipro](../../nixos-options/programs/minipro.md#programsminiproenable).

- [mmsd](https://gitlab.com/kop316/mmsd), a lower level daemon that transmits and receives MMSes. Available as [services.mmsd](../../nixos-options/services/mmsd.md#servicesmmsdenable).

- [monica](https://www.monicahq.com), an open source personal CRM. Available as [services.monica](../../nixos-options/services/monica.md#servicesmonicaenable).

- [networkd-dispatcher](https://gitlab.com/craftyguy/networkd-dispatcher), a dispatcher service for systemd-networkd connection status changes. Available as [services.networkd-dispatcher](../../nixos-options/services/networkd-dispatcher.md#servicesnetworkd-dispatcherenable).

- [nimdow](https://github.com/avahe-kellenberger/nimdow), a window manager written in Nim, inspired by dwm. Available as [services.xserver.windowManager.nimdow.enable](../../nixos-options/services/xserver/windowManager.md#servicesxserverwindowmanagernimdowenable).

- [opensearch](https://opensearch.org), a search server alternative to Elasticsearch. Available as [services.opensearch](../../nixos-options/services/opensearch.md#servicesopensearchenable).

- [openvscode-server](https://github.com/gitpod-io/openvscode-server), run VS Code on a remote machine with access through a modern web browser from any device, anywhere. Available as [services.openvscode-server](../../nixos-options/services/openvscode-server.md#servicesopenvscode-serverenable).

- [peroxide](https://github.com/ljanyst/peroxide), a fork of the official [ProtonMail bridge](https://github.com/ProtonMail/proton-bridge) that aims to be similar to [Hydroxide](https://github.com/emersion/hydroxide). Available as `services.peroxide`.

- [photoprism](https://photoprism.app/), a AI-powered photos app for the decentralized web. Available as [services.photoprism](../../nixos-options/services/photoprism.md#servicesphotoprismenable).

- [Pixelfed](https://pixelfed.org/), an Instagram-like ActivityPub server. Available as [services.pixelfed](../../nixos-options/services/pixelfed.md#servicespixelfedenable).

- [PufferPanel](https://pufferpanel.com), a game server management panel designed to be easy to use. Available as [services.pufferpanel](../../nixos-options/services/pufferpanel.md#servicespufferpanelenable).

- [QDMR](https://dm3mat.darc.de/qdmr/), a GUI application and command line tool for programming DMR radios [programs.qdmr](../../nixos-options/programs/qdmr.md#programsqdmrenable).

- [readarr](https://github.com/Readarr/Readarr), book manager and automation (Sonarr for ebooks). Available as [services.readarr](../../nixos-options/services/readarr.md#servicesreadarrenable).

- [ReGreet](https://github.com/rharish101/ReGreet), a clean and customizable greeter for greetd. Available as `programs.regreet.enable`.

- [rshim](https://github.com/Mellanox/rshim-user-space), the user-space rshim driver for the BlueField SoC. Available as [services.rshim](../../nixos-options/services/rshim.md#servicesrshimenable).

- [SFTPGo](https://github.com/drakkan/sftpgo), a fully featured and highly configurable SFTP server with optional HTTP/S, FTP/S and WebDAV support. Available as [services.sftpgo](../../nixos-options/services/sftpgo.md#servicessftpgoenable).

- [sharing](https://github.com/parvardegr/sharing), a command-line tool to share directories and files from the CLI to iOS and Android devices without the need of an extra client app. Available as [programs.sharing](../../nixos-options/programs/sharing.md#programssharingenable).

- [sniffnet](https://github.com/GyulyVGC/sniffnet), an application to monitor your network traffic. Available as [programs.sniffnet](../../nixos-options/programs/sniffnet.md#programssniffnetenable).

- [stargazer](https://sr.ht/~zethra/stargazer/), a fast and easy to use Gemini server. Available as [services.stargazer](../../nixos-options/services/stargazer.md#servicesstargazerenable).

- [stevenblack-blocklist](https://github.com/StevenBlack/hosts), a unified hosts file with base extensions for blocking unwanted websites. Available as [networking.stevenblack](../../nixos-options/networking/stevenblack.md#networkingstevenblackenable).

- [systemd-repart](https://www.freedesktop.org/software/systemd/man/systemd-repart.service.html), grow and add partitions to a partition table. Available as `systemd.repart` and `boot.initrd.systemd.repart`

- [trippy](https://github.com/fujiapple852/trippy), a network diagnostic tool. Available as [programs.trippy](../../nixos-options/programs/trippy.md#programstrippyenable).

- [tts](https://github.com/coqui-ai/TTS), a battle-tested deep learning toolkit for Text-to-Speech. Multiple servers may be configured below [services.tts.servers](../../nixos-options/services/tts.md#servicesttsservers).

- [ulogd](https://www.netfilter.org/projects/ulogd/index.html), a userspace logging daemon for netfilter/iptables related logging. Available as [services.ulogd](../../nixos-options/services/ulogd.md#servicesulogdenable).

- [v2rayA](https://v2raya.org), a Linux web GUI client of Project V which supports V2Ray, Xray, SS, SSR, Trojan and Pingtunnel. Available as [services.v2raya](../../nixos-options/services/v2raya.md#servicesv2rayaenable).

- [v4l2-relayd](https://git.launchpad.net/v4l2-relayd), a streaming relay for v4l2loopback using gstreamer. Available as [services.v4l2-relayd](../../nixos-options/services/v4l2-relayd.md#servicesv4l2-relaydinstancesnameenable).

- [vault-agent](https://developer.hashicorp.com/vault/docs/agent), a template renderer and API auth proxy for HashiCorp Vault, similar to `consul-template`. Available as [services.vault-agent](../../nixos-options/services/vault-agent.md#servicesvault-agentinstances).

- [webhook](https://github.com/adnanh/webhook), a lightweight webhook server. Available as [services.webhook](../../nixos-options/services/webhook.md#serviceswebhookenable).

- [wgautomesh](https://git.deuxfleurs.fr/Deuxfleurs/wgautomesh), a simple utility to help connect wireguard nodes together in a full mesh topology. Available as [services.wgautomesh](../../nixos-options/services/wgautomesh.md#serviceswgautomeshenable).

- [woodpecker](https://woodpecker-ci.org/), a simple CI engine with great extensibility. Available as [services.woodpecker-server](../../nixos-options/services/woodpecker-server.md#serviceswoodpecker-serverenable) and [services.woodpecker-agents](../../nixos-options/services/woodpecker-agents.md#serviceswoodpecker-agentsagentsnameenable).

- [wstunnel](https://github.com/erebe/wstunnel), a proxy tunnelling arbitrary TCP or UDP traffic through a WebSocket connection. Available as [services.wstunnel](../../nixos-options/services/wstunnel.md#serviceswstunnelenable).
