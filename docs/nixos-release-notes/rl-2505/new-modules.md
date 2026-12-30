---
title: "Release 25.05 (“Warbler”, 2025.05/23): New Modules"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-25.05-new-modules"
license: "MIT"
part_of: "rl-2505.md"
---

# Release 25.05 (“Warbler”, 2025.05/23): New Modules

- [AmneziaVPN](https://amnezia.org/en), a self-hostable open-source VPN client, is available in two variants:

  - [programs.amnezia-vpn](../../nixos-options/programs/amnezia-vpn.md#programsamnezia-vpnenable): a GUI client which can also deploy a VPN endpoint to a remote server
  - `networking.wireguard` adds support for the [AmneziaWG](https://docs.amnezia.org/documentation/amnezia-wg/) variant of the protocol, featuring better masking against Deep Packet Inspection. The variant to be used is set per interface as `networking.wireguard.interfaces.<name>.type`, defaulting to wireguard.

- [Bazecor](https://github.com/Dygmalab/Bazecor), the graphical configurator for Dygma Products. Available as [programs.bazecor](../../nixos-options/programs/bazecor.md#programsbazecorenable).

- [Bonsai](https://git.sr.ht/~stacyharper/bonsai), a general-purpose event mapper/state machine primarily used to create complex key shortcuts, and as part of the [SXMO](https://sxmo.org/) desktop environment. Available as [services.bonsaid](../../nixos-options/services/bonsaid.md#servicesbonsaidenable).

- [scanservjs](https://github.com/sbs20/scanservjs/), a web UI for SANE scanners. Available at [services.scanservjs](../../nixos-options/services/scanservjs.md#servicesscanservjsenable).

- [Kimai](https://www.kimai.org/), a web-based multi-user time-tracking application. Available as [services.kimai](../../nixos-options/services/kimai.md#serviceskimaisites).

- [Kismet](https://www.kismetwireless.net/), a Wi-Fi, Bluetooth, and RF monitoring application supporting a wide range of hardware. Available as [services.kismet](../../nixos-options/services/kismet.md#serviceskismetenable).

- [vwifi](https://github.com/Raizo62/vwifi), a Wi-Fi simulator daemon leveraging the `mac80211_hwsim` and `vhost_vsock` kernel modules for efficient simulation of multi-node Wi-Fi networks. Available as [services.vwifi](../../nixos-options/services/vwifi.md#servicesvwificlientenable).

- [Oncall](https://oncall.tools), a web-based calendar tool designed for scheduling and managing on-call shifts. Available as [services.oncall](../../nixos-options/services/oncall.md#servicesoncallenable).

- [Homer](https://homer-demo.netlify.app/), a very simple static homepage for your server. Available as [services.homer](../../nixos-options/services/homer.md#serviceshomerenable).

- [Ghidra](https://ghidra-sre.org/), a software reverse engineering (SRE) suite of tools. Available as [programs.ghidra](../../nixos-options/programs/ghidra.md#programsghidraenable).

- [Omnom](https://github.com/asciimoo/omnom), a webpage bookmarking and snapshotting service. Available as [services.omnom](../../nixos-options/services/omnom.md#servicesomnomenable).

- [Yggdrasil-Jumper](https://github.com/one-d-wide/yggdrasil-jumper), an independent project that aims to transparently reduce latency of a connection over Yggdrasil network, utilizing NAT traversal to automatically bypass intermediary nodes. Available as [services.yggdrasil-jumper](../../nixos-options/services/yggdrasil-jumper.md#servicesyggdrasil-jumperenable).

- [xpad-noone](https://github.com/medusalix/xpad-noone) is the original upstream xpad driver from the Linux kernel with support for Xbox One controllers removed — especially useful for people who want to use an XBox One controller under the `xone` driver and an Xbox 360 controller under the `xpad` driver at the same time. Available as [hardware.xpad-noone](../../nixos-options/hardware/xpad-noone.md#hardwarexpad-nooneenable).

- [uMurmur](https://umurmur.net), minimalistic Mumble server primarily targeted to run on embedded computers. Available as [services.umurmur](../../nixos-options/services/umurmur.md#servicesumurmurenable).

- [Zenoh](https://zenoh.io/), a pub/sub/query protocol with low overhead. The Zenoh router daemon is available as [services.zenohd](../../nixos-options/services/zenohd.md#serviceszenohdenable).

- [ytdl-sub](https://github.com/jmbannon/ytdl-sub), a tool that downloads media via yt-dlp and prepares it for your favorite media player, including Kodi, Jellyfin, Plex, Emby, and modern music players. Available as [services.ytdl-sub](../../nixos-options/services/ytdl-sub.md#servicesytdl-subinstances).

- [MaryTTS](https://github.com/marytts/marytts), an open-source, multilingual text-to-speech synthesis system written in pure Java. Available as [services.marytts](../../nixos-options/services/marytts.md#servicesmaryttsenable).

- [Continuwuity](https://continuwuity.org/), a federated chat server implementing the Matrix protocol, forked from Conduwuit. Available as [services.matrix-continuwuity](../../nixos-options/services/matrix-continuwuity.md#servicesmatrix-continuwuityenable).

- [Reposilite](https://reposilite.com), a lightweight and easy-to-use repository manager for Maven-based artifacts in the JVM ecosystem. Available as [services.reposilite](../../nixos-options/services/reposilite.md#servicesreposiliteenable).

- [networking.modemmanager](../../nixos-options/networking/modemmanager.md#networkingmodemmanagerenable) has been split out of [networking.networkmanager](../../nixos-options/networking/networkmanager.md#networkingnetworkmanagerenable). NetworkManager still enables ModemManager by default, but options exist now to run NetworkManager without ModemManager.

- [Routinator 3000](https://nlnetlabs.nl/projects/routing/routinator/), a full-featured RPKI Relying Party software package that runs as a service which periodically downloads and verifies RPKI data. Available as [services.routinator](../../nixos-options/services/routinator.md#servicesroutinatorenable).

- [doh-server](https://github.com/m13253/dns-over-https), a high performance DNS over HTTPS server. Available as [services.doh-server](../../nixos-options/services/doh-server.md#servicesdoh-serverenable).

- [ncps](https://github.com/kalbasit/ncps), a Nix binary cache proxy service implemented in Go using [go-nix](https://github.com/nix-community/go-nix). Available as [services.ncps](../../nixos-options/services/ncps.md#servicesncpsenable).

- [Readeck](https://readeck.org/), a read-it later web-application. Available as [services.readeck](../../nixos-options/services/readeck.md#servicesreadeckenable).

- [EasyTier](https://github.com/EasyTier/EasyTier), a decentralized VPN solution. Available as [services.easytier](../../nixos-options/services/easytier.md#serviceseasytierenable).

- [Traccar](https://www.traccar.org/), a modern GPS Tracking Platform. Available as [services.traccar](../../nixos-options/services/traccar.md#servicestraccarenable).

- [Memos](https://www.usememos.com/), a privacy-first, lightweight note-taking solution that allows you to effortlessly capture and share your ideas. Available as [services.memos](../../nixos-options/services/memos.md#servicesmemosenable).

- [Schroot](https://codeberg.org/shelter/reschroot), a lightweight virtualisation tool. Securely enter a chroot and run a command or login shell. Available as [programs.schroot](../../nixos-options/programs/schroot.md#programsschrootenable).

- [Firezone](https://firezone.dev), an enterprise-ready zero-trust access platform built on WireGuard. This includes the server stack as [services.firezone.server.enable](../../nixos-options/services/firezone.md#servicesfirezoneserverenable), a TURN/STUN relay service as [services.firezone.relay.enable](../../nixos-options/services/firezone.md#servicesfirezonerelayenable), a gateway service as [services.firezone.gateway.enable](../../nixos-options/services/firezone.md#servicesfirezonegatewayenable), a headless client as [services.firezone.headless-client.enable](../../nixos-options/services/firezone.md#servicesfirezoneheadless-clientenable) and a GUI client as [services.firezone.gui-client.enable](../../nixos-options/services/firezone.md#servicesfirezonegui-clientenable).

- [crab-hole](https://github.com/LuckyTurtleDev/crab-hole), a cross platform Pi-hole clone written in Rust using hickory-dns/trust-dns. Available as [services.crab-hole](../../nixos-options/services/crab-hole.md#servicescrab-holeenable).

- [agnos](https://github.com/krtab/agnos), a program that obtains TLS certificates from an ACME provider via the DNS-01 challenge without using third-party DNS provider APIs. Available as [security.agnos](../../nixos-options/security/agnos.md#securityagnosenable).

- [zwave-js-ui](https://zwave-js.github.io/zwave-js-ui/), a full featured Z-Wave Control Panel and MQTT Gateway. Available as [services.zwave-js-ui](../../nixos-options/services/zwave-js-ui.md#serviceszwave-js-uienable).

- [Pinchflat](https://github.com/kieraneglin/pinchflat), a selfhosted YouTube media manager used to track channels and download videos on release. Available as [services.pinchflat](../../nixos-options/services/pinchflat.md#servicespinchflatenable).

- [Amazon CloudWatch Agent](https://github.com/aws/amazon-cloudwatch-agent), the official telemetry collector for AWS CloudWatch and AWS X-Ray. Available as [services.amazon-cloudwatch-agent](../../nixos-options/services/amazon-cloudwatch-agent.md#servicesamazon-cloudwatch-agentenable).

- [Fluent Bit](https://github.com/fluent/fluent-bit), a fast Log, Metrics and Traces Processor and Forwarder. Available as [services.fluent-bit](../../nixos-options/services/fluent-bit.md#servicesfluent-bitenable).

- [Bat](https://github.com/sharkdp/bat), a [cat(1)](https://www.gnu.org/software/coreutils/manual/html_node/cat-invocation.html) clone with wings. Available as [programs.bat](../../nixos-options/programs/bat.md#programsbatenable).

- [Autotier](https://github.com/45Drives/autotier), a passthrough FUSE filesystem. Available as [services.autotierfs](../../nixos-options/services/autotierfs.md#servicesautotierfsenable).

- [PostgREST](https://postgrest.org), a standalone web server that turns your PostgreSQL database directly into a RESTful API. Available as [services.postgrest](../../nixos-options/services/postgrest.md#servicespostgrestenable).

- [postgres-websockets](https://github.com/diogob/postgres-websockets), a middleware that adds websockets capabilities on top of PostgreSQL's asynchronous notifications using LISTEN and NOTIFY commands. Available as [services.postgres-websockets](../../nixos-options/services/postgres-websockets.md#servicespostgres-websocketsenable).

- [µStreamer](https://github.com/pikvm/ustreamer), a lightweight MJPEG-HTTP streamer. Available as [services.ustreamer](../../nixos-options/services/ustreamer.md#servicesustreamerenable).

- [Whoogle Search](https://github.com/benbusby/whoogle-search), a self-hosted, ad-free, privacy-respecting metasearch engine. Available as [services.whoogle-search](../../nixos-options/services/whoogle-search.md#serviceswhoogle-searchenable).

- [autobrr](https://autobrr.com), a modern download automation tool for torrents and usenets. Available as [services.autobrr](../../nixos-options/services/autobrr.md#servicesautobrrenable).

- [cross-seed](https://www.cross-seed.org), a tool to set-up fully automatic cross-seeding of torrents. Available as [services.cross-seed](../../nixos-options/services/cross-seed.md#servicescross-seedenable).

- [Froide-Govplan](https://github.com/okfde/froide-govplan), a web application government planer. Available as [services.froide-govplan](../../nixos-options/services/froide-govplan.md#servicesfroide-govplanenable).

- [agorakit](https://github.com/agorakit/agorakit), an organization tool for citizens' collectives. Available with [services.agorakit](../../nixos-options/services/agorakit.md#servicesagorakitenable).

- [vivid](https://github.com/sharkdp/vivid), a generator for `LS_COLOR`. Available as [programs.vivid](../../nixos-options/programs/vivid.md#programsvividenable).

- [matrix-alertmanager](https://github.com/jaywink/matrix-alertmanager), a bot to receive Alertmanager webhook events and forward them to chosen Matrix rooms. Available as [services.matrix-alertmanager](../../nixos-options/services/matrix-alertmanager.md#servicesmatrix-alertmanagerenable).

- [waagent](https://github.com/Azure/WALinuxAgent), the Microsoft Azure Linux Agent (waagent) manages Linux provisioning and VM interaction with the Azure Fabric Controller. Available with [services.waagent](../../nixos-options/services/waagent.md#serviceswaagentenable).

- [nfc-nci](https://github.com/StarGate01/ifdnfc-nci), an alternative NFC stack and PC/SC driver for the NXP PN54x chipset, commonly found in Lenovo systems as NXP1001 (NPC300). Available as [hardware.nfc-nci](../../nixos-options/hardware/nfc-nci.md#hardwarenfc-ncienable).

- [grav](https://getgrav.org/), a modern flat-file CMS. Available with [services.grav](../../nixos-options/services/grav.md#servicesgravenable).

- [duckdns](https://www.duckdns.org), free dynamic DNS. Available with [services.duckdns](../../nixos-options/services/duckdns.md#servicesduckdnsenable).

- [Zoxide](https://github.com/ajeetdsouza/zoxide), a smarter cd command, inspired by z and autojump. Available as [programs.zoxide](../../nixos-options/programs/zoxide.md#programszoxideenable).

- [victorialogs](https://docs.victoriametrics.com/victorialogs/), log database from VictoriaMetrics. Available as [services.victorialogs](../../nixos-options/services/victorialogs.md#servicesvictorialogsenable).

- [gokapi](https://github.com/Forceu/Gokapi), Lightweight selfhosted Firefox Send alternative without public upload. AWS S3 supported. Available with [services.gokapi](../../nixos-options/services/gokapi.md#servicesgokapienable).

- [nostr-rs-relay](https://git.sr.ht/~gheartsfield/nostr-rs-relay/), This is a nostr relay, written in Rust. Available as [services.nostr-rs-relay](../../nixos-options/services/nostr-rs-relay.md#servicesnostr-rs-relayenable).

- [haven](https://github.com/bitvora/haven), is a high availability vault for events on nostr. Available as [services.haven](../../nixos-options/services/haven.md#serviceshavenenable).

- [strfry](https://github.com/hoytech/strfry), a relay for the nostr protocol. Available as [services.strfry](../../nixos-options/services/strfry.md#servicesstrfryenable).

- [Prometheus Node Cert Exporter](https://github.com/amimof/node-cert-exporter), a prometheus exporter to check for SSL cert expiry. Available as [services.prometheus.exporters.node-cert](../../nixos-options/services/prometheus/exporters/node-cert.md#servicesprometheusexportersnode-certenable).

- [Actual Budget](https://actualbudget.org/), a local-first personal finance app. Available as [services.actual](../../nixos-options/services/actual.md#servicesactualenable).

- [immich-public-proxy](https://github.com/alangrainger/immich-public-proxy), a proxy for sharing Immich albums without exposing the Immich API. Available as [services.immich-public-proxy](../../nixos-options/services/immich-public-proxy.md#servicesimmich-public-proxyenable).

- [Omada Software Controller](https://www.tp-link.com/us/business-networking/omada-sdn-controller/omada-software-controller), a professional and free on-premises controller for the Omada Software Defined Networking (SDN) platform, provides centralized management of Omada access points, switches and routers. Available as [services.omada](../../nixos-options/services/omada.md#servicesomadaenable).

- [Zipline](https://zipline.diced.sh/), a ShareX/file upload server that is easy to use, packed with features, and with an easy setup. Available as [services.zipline](../../nixos-options/services/zipline.md#servicesziplineenable).

- [GlitchTip](https://glitchtip.com/), an open source Sentry API compatible error tracking platform. Available as [services.glitchtip](../../nixos-options/services/glitchtip.md#servicesglitchtipenable).

- [`yarr`](https://github.com/nkanaev/yarr), a small, web-based feed aggregator and RSS reader. Available as [services.yarr](../../nixos-options/services/yarr.md#servicesyarrenable).

- [OliveTin](https://www.olivetin.app/), gives safe and simple access to predefined shell commands from a web interface. Available as [services.olivetin](../../nixos-options/services/olivetin.md#servicesolivetinenable).

- [alertmanager-ntfy](https://github.com/alexbakker/alertmanager-ntfy), forwards Prometheus Alertmanager notifications to ntfy.sh. Available as [services.prometheus.alertmanager-ntfy](../../nixos-options/services/prometheus.md#servicesprometheusalertmanager-ntfyenable).

- [Stash](https://github.com/stashapp/stash), an organizer for your adult videos/images, written in Go. Available as [services.stash](../../nixos-options/services/stash.md#servicesstashenable).

- [vsmartcard-vpcd](https://frankmorgner.github.io/vsmartcard/virtualsmartcard/README.html), a virtual smart card driver. Available as [services.vsmartcard-vpcd](../../nixos-options/services/vsmartcard-vpcd.md#servicesvsmartcard-vpcdenable).

- [Fider](https://fider.io/), an open platform to collect and prioritize feedback. Available as [services.fider](../../nixos-options/services/fider.md#servicesfiderenable).

- [PDS](https://github.com/bluesky-social/pds), Personal Data Server for [bsky](https://bsky.social/). Available as `services.pds`.

- [Anubis](https://github.com/TecharoHQ/anubis), a scraper defense software. Available as [services.anubis](../../nixos-options/services/anubis.md#servicesanubisdefaultoptions).

- [synapse-auto-compressor](https://github.com/matrix-org/rust-synapse-compress-state?tab=readme-ov-file#automated-tool-synapse_auto_compressor), a rust-based matrix-synapse state compressor for postgresql. Available as [services.synapse-auto-compressor](../../nixos-options/services/synapse-auto-compressor.md#servicessynapse-auto-compressorenable).

- [mqtt-exporter](https://github.com/kpetremann/mqtt-exporter/), a Prometheus exporter for exposing messages from MQTT. Available as [services.prometheus.exporters.mqtt](../../nixos-options/services/prometheus/exporters/mqtt.md#servicesprometheusexportersmqttenable).

- [pocket-id](https://pocket-id.org/), an OIDC provider with passkeys support. Available as [services.pocket-id](../../nixos-options/services/pocket-id.md#servicespocket-idenable).

- [nvidia-gpu](https://github.com/utkuozdemir/nvidia_gpu_exporter), a Prometheus exporter that scrapes `nvidia-smi` for GPU metrics. Available as [services.prometheus.exporters.nvidia-gpu](../../nixos-options/services/prometheus/exporters/nvidia-gpu.md#servicesprometheusexportersnvidia-gpuenable).

- [Lavalink](https://github.com/lavalink-devs/Lavalink), a standalone audio sending node based on Lavaplayer and Koe. Available as [services.lavalink](../../nixos-options/services/lavalink.md#serviceslavalinkenable).

- [OpenGamepadUI](https://github.com/ShadowBlip/OpenGamepadUI/), an open source gamepad-native game launcher and overlay for Linux. Available as [programs.opengamepadui](../../nixos-options/programs/opengamepadui.md#programsopengamepaduienable).

- [InputPlumber](https://github.com/ShadowBlip/InputPlumber/), an open source input router and remapper daemon for Linux. Available as [services.inputplumber](../../nixos-options/services/inputplumber.md#servicesinputplumberenable).

- [`dump1090-fa`](https://github.com/flightaware/dump1090), a simple Mode S decoder for RTLSDR devices with a web interface. Available as [services.dump1090-fa](../../nixos-options/services/dump1090-fa.md#servicesdump1090-faenable).

- [PowerStation](https://github.com/ShadowBlip/PowerStation/), an open source TDP control and performance daemon with DBus interface for Linux. Available as [services.powerstation](../../nixos-options/services/powerstation.md#servicespowerstationenable).

- [`g3proxy`](https://github.com/bytedance/g3), an open source enterprise forward proxy from ByteDance, similar to Squid or tinyproxy. Available as [services.g3proxy](../../nixos-options/services/g3proxy.md#servicesg3proxyenable).

- [OpenCloud](https://opencloud.eu/), an open-source, modern file-sync and sharing platform. It is a fork of oCIS, a ground-up rewrite of the well-known PHP-based NextCloud server. Available as [services.opencloud](../../nixos-options/services/opencloud.md#servicesopencloudenable).

- [echoip](https://github.com/mpolden/echoip), a simple service for looking up your IP address. Available as [services.echoip](../../nixos-options/services/echoip.md#servicesechoipenable).

- [whoami](https://github.com/traefik/whoami), a tiny Go server that prints OS information and HTTP request to output. Available as [services.whoami](../../nixos-options/services/whoami.md#serviceswhoamienable).

- [LiteLLM](https://github.com/BerriAI/litellm), a LLM Gateway to provide model access, fallbacks and spend tracking across 100+ LLMs. All in the OpenAI format. Available as [services.litellm](../../nixos-options/services/litellm.md#serviceslitellmenable).

- [Buffyboard](https://gitlab.postmarketos.org/postmarketOS/buffybox/-/tree/master/buffyboard), a framebuffer on-screen keyboard. Available as [services.buffyboard](../../nixos-options/services/buffyboard.md#servicesbuffyboardenable).

- [KanBoard](https://github.com/kanboard/kanboard), a project management tool that focuses on the Kanban methodology. Available as [services.kanboard](../../nixos-options/services/kanboard.md#serviceskanboardenable).

- [git-worktree-switcher](https://github.com/mateusauler/git-worktree-switcher), switch between git worktrees with speed. Available as [programs.git-worktree-switcher](../../nixos-options/programs/git-worktree-switcher.md#programsgit-worktree-switcherenable).

- [GLPI-Agent](https://github.com/glpi-project/glpi-agent), GLPI Agent. Available as [services.glpiAgent](../../nixos-options/services/glpiAgent.md#servicesglpiagentenable).

- [pgBackRest](https://pgbackrest.org), a reliable backup and restore solution for PostgreSQL. Available as [services.pgbackrest](../../nixos-options/services/pgbackrest.md#servicespgbackrestenable).

- [Recyclarr](https://github.com/recyclarr/recyclarr) a TRaSH Guides synchronizer for Sonarr and Radarr. Available as [services.recyclarr](../../nixos-options/services/recyclarr.md#servicesrecyclarrenable).

- [Rebuilderd](https://github.com/kpcyrd/rebuilderd) an independent verification of binary packages - Reproducible Builds. Available as [services.rebuilderd](../../nixos-options/services/rebuilderd.md#servicesrebuilderdenable).

- [Limine](https://github.com/limine-bootloader/limine) a modern, advanced, portable, multiprotocol bootloader and boot manager. Available as [boot.loader.limine](../../nixos-options/boot/loader.md#bootloaderlimineenable).

- [tee-supplicant](https://github.com/OP-TEE/optee_client), a userspace supplicant for OP-TEE OS. Available as [services.tee-supplicant](../../nixos-options/services/tee-supplicant.md#servicestee-supplicantenable).

- [Orthanc](https://orthanc.uclouvain.be/) a lightweight, RESTful DICOM server for healthcare and medical research. Available as [services.orthanc](../../nixos-options/services/orthanc.md#servicesorthancenable).

- [Docling Serve](https://github.com/docling-project/docling-serve) running [Docling](https://github.com/docling-project/docling) as an API service. Available as [services.docling-serve](../../nixos-options/services/docling-serve.md#servicesdocling-serveenable).

- [Pareto Security](https://paretosecurity.com/) is an alternative to corporate compliance solutions for companies that care about security but know it doesn't have to be invasive. Available as [services.paretosecurity](../../nixos-options/services/paretosecurity.md#servicesparetosecurityenable).

- [GNU Rush](https://gnu.org/software/rush/) is a Restricted User Shell, designed for systems providing limited remote access to their resources. Available as [programs.rush](../../nixos-options/programs/rush.md#programsrushenable).

- [ipfs-cluster](https://ipfscluster.io/), Pinset orchestration for IPFS. Available as [services.ipfs-cluster](../../nixos-options/services/ipfs-cluster.md#servicesipfs-clusterenable).

- [bitbox-bridge](https://github.com/BitBoxSwiss/bitbox-bridge), a bridge software that connects BitBox hardware wallets to computers & web wallets like [Rabby](https://rabby.io/). Allows one to interact & transact with smart contracts, Web3 websites & financial services without storing private keys anywhere other than the hardware wallet. Available as [services.bitbox-bridge](../../nixos-options/services/bitbox-bridge.md#servicesbitbox-bridgeenable).

- [GoDNS](https://github.com/TimothyYe/godns), a dynamic DNS client written in Go, which supports multiple DNS providers. Available as [services.godns](../../nixos-options/services/godns.md#servicesgodnsenable).

- [CookCLI](https://cooklang.org/cli/) Server, a web UI for cooklang recipes. Available as [services.cook-cli](../../nixos-options/services/cook-cli.md#servicescook-clienable).

- [Prometheus eBPF Exporter](https://github.com/cloudflare/ebpf_exporter), Prometheus exporter for custom eBPF metrics. Available as [services.prometheus.exporters.ebpf](../../nixos-options/services/prometheus/exporters/ebpf.md#servicesprometheusexportersebpfenable).
