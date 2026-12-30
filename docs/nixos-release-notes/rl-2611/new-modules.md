---
title: "Release 26.11 (\"Zokor\", 2026.12/03): New Modules"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-26.11-new-modules"
license: "MIT"
part_of: "rl-2611.md"
---

# Release 26.11 ("Zokor", 2026.12/03): New Modules

- [Brave](https://brave.com), a Chromium-based web browser. Available as [programs.brave](../../nixos-options/programs/brave.md#programsbraveenable). Note that if you were previously configuring Brave via [programs.chromium](../../nixos-options/programs/chromium.md#programschromiumenable), you can only use one of the two modules; using `programs.brave` is recommended.

- Management of `$XDG_*_HOME` environment variables from [XDG Base Directory specification](https://specifications.freedesktop.org/basedir-spec/latest/). Available as [xdg.directories](../../nixos-options/xdg.md#xdgdirectoriesenable).

- Enable [Dux Calendar](../../nixos-options/programs/dux-calendar.md#programsdux-calendarenable):

  ```nix
  {
    programs.dux-calendar.enable = true;
  }
  ```

  Dux Calendar is a standalone calendar application with background sync and reminders. Enable session startup with [programs.dux-calendar.systemd.enable](../../nixos-options/programs/dux-calendar.md#programsdux-calendarsystemdenable).

- Enable [Dux Files](../../nixos-options/programs/dux-files.md#programsdux-filesenable):

  ```nix
  {
    programs.dux-files.enable = true;
  }
  ```

  Dux Files is a standalone file manager for Wayland. Enable session startup with [programs.dux-files.systemd.enable](../../nixos-options/programs/dux-files.md#programsdux-filessystemdenable). Register its file-chooser portal with [programs.dux-files.portal.enable](../../nixos-options/programs/dux-files.md#programsdux-filesportalenable).

- [openbao-agent](https://openbao.org/docs/agent-and-proxy/agent/), a client daemon that authenticates to OpenBao and renders secrets to files via templates. Available as [services.openbao-agent](../../nixos-options/services/openbao-agent.md#servicesopenbao-agentinstances).

- [bootvine](https://codeberg.org/wvhulle/bootvine), a boot animation that shows systemd jobs at boot and shutdown as a live dependency tree on the console, similar to nix-output-monitor. Available as [services.bootvine](../../nixos-options/services/bootvine.md#servicesbootvineenable).

- [Atlantis](https://github.com/runatlantis/atlantis), a tool for automating Terraform pull requests. Available as [services.atlantis](../../nixos-options/services/atlantis.md#servicesatlantisenable).

- [Ghostfolio](https://github.com/ghostfolio/ghostfolio), an open source wealth management software. Available as [services.ghostfolio](../../nixos-options/services/ghostfolio.md#servicesghostfolioenable).

- [Gradient](https://github.com/wavelens/gradient), a Nix-based continuous integration system. Available as [services.gradient](../../nixos-options/services/gradient.md#servicesgradientenable).

- [Portmaster](https://safing.io/portmaster/), a privacy-focused application firewall, is available through [services.portmaster](../../nixos-options/services/portmaster.md#servicesportmasterenable).

- [tlsrouter](https://github.com/inetaf/tcpproxy), a TLS proxy that routes connections to backends based on the TLS SNI (Server Name Indication) of the TLS handshake, is available through [services.tlsrouter](../../nixos-options/services/tlsrouter.md#servicestlsrouterenable).

- [dufs](https://github.com/sigoden/dufs), a file server with WebDAV support, is available through [services.dufs](../../nixos-options/services/dufs.md#servicesdufsenable).

- [btrfs-heatmap](https://github.com/knorrie/btrfs-heatmap), a setcap wrapper for the `btrfs-heatmap` package, which visualizes how a Btrfs filesystem uses the underlying block devices. Available as [programs.btrfs-heatmap](../../nixos-options/programs/btrfs-heatmap.md#programsbtrfs-heatmapenable).

- [compsize](https://github.com/kilobyte/compsize), a setcap wrapper for the `compsize` package, a CLI utility to inspect compression types and ratios on Btrfs filesystems. Available as [programs.compsize](../../nixos-options/programs/compsize.md#programscompsizeenable).

- [tranquil](https://tangled.org/tranquil.farm/tranquil-pds) is an ATProto PDS (personal data server) implementation in Rust. A featureful, spec conscious and community driven alternative to the Bluesky reference implementation PDS. Available as [services.tranquil-pds](../../nixos-options/services/tranquil-pds.md#servicestranquil-pdsenable).

- [Zerobyte](https://github.com/nicotsx/zerobyte), backup automation for self-hosters built on top of restic, with a web interface to schedule, manage and monitor encrypted backups. Available as [services.zerobyte](../../nixos-options/services/zerobyte.md#serviceszerobyteenable).

- [Cardwire](https://github.com/OpenGamingCollective/cardwire), a GPU manager for Linux that uses eBPF+LSM hooks to control GPUs. Available as [services.cardwired](../../nixos-options/services/cardwired.md#servicescardwiredenable).

- [UniFi Endpoint](https://ui.com/download/app/identity-desktop), Ubiquiti's UniFi Identity VPN and WiFi client. Available as [programs.unifi-endpoint](../../nixos-options/programs/unifi-endpoint.md#programsunifi-endpointenable).

- [devenv](https://devenv.sh/), fast, declarative, reproducible and composable developer environments. Available as [programs.devenv](../../nixos-options/programs/devenv.md#programsdevenvenable).

- [Yopass](https://yopass.se/), a secure way to share secrets, passwords and files. Available as [services.yopass](../../nixos-options/services/yopass.md#servicesyopassenable).

- [Moonlight Qt](https://moonlight-stream.org/), a client for playing your PC games on almost any device. Available as [programs.moonlight-qt](../../nixos-options/programs/moonlight-qt.md#programsmoonlight-qtenable).

- [udp514-journal](https://github.com/eworm-de/udp514-journal), a service to forward remote syslog messages to systemd-journal. Available as [services.udp514-journal](../../nixos-options/services/udp514-journal.md#servicesudp514-journalenable).

- [Twenty](https://twenty.com), the open alternative to Salesforce, designed for AI. Available as [services.twenty](../../nixos-options/services/twenty.md#servicestwentyenable).

- [RomM](https://romm.app/), a self-hosted ROM manager and player. Available as [services.romm](../../nixos-options/services/romm.md#servicesrommenable).

- [scx_loader](https://github.com/sched-ext/scx-loader), a system daemon and DBus-based loader for sched_ext schedulers. `scxctl` is the command-line client for interacting with the loader, allowing users to switch schedulers, modes, and arguments dynamically. Available as [services.scx-loader](../../nixos-options/services/scx-loader.md#servicesscx-loaderenable).

- [Renderdoc](https://renderdoc.org/), a graphics debugger for Vulkan, D3D11, D3D12, OpenGL, and OpenGL ES. Available as [programs.renderdoc](../../nixos-options/programs/renderdoc.md#programsrenderdocenable).

- [tap](https://github.com/bluesky-social/indigo/tree/main/cmd/tap), an ATProtocol firehose synchronisation utility. Available as [services.tap](../../nixos-options/services/tap.md#servicestapenable).

- [Nezha](https://github.com/nezhahq/nezha), a self-hosted, lightweight server and website monitoring and O&M tool. Available as [services.nezha](../../nixos-options/services/nezha.md#servicesnezhaenable).

- [LibreQoS](https://libreqos.io/), a traffic shaping and quality-of-experience management platform for ISPs. Available as [services.libreqos](../../nixos-options/services/libreqos.md#serviceslibreqosenable).

- [OmniRoute](https://www.omniroute.online/), an AI gateway supporting more than 300 providers. Available as [services.omniroute](../../nixos-options/services/omniroute.md#servicesomnirouteenable).

- [Noctalia](https://noctalia.dev), a sleek and customizable desktop shell crafted for Wayland. Available as [programs.noctalia](../../nixos-options/programs/noctalia.md#programsnoctaliaenable).

- [Watt](https://github.com/NotAShelf/watt), a CPU frequency and power management daemon for Linux. Available as [services.watt](../../nixos-options/services/watt.md#serviceswattenable).

- [OnlyOffice](https://www.onlyoffice.com), a free and open-source office suite. Available as [programs.onlyoffice](../../nixos-options/programs/onlyoffice.md#programsonlyofficeenable).

- [mail-tlsa-check-exporter](https://github.com/ietf-tools/mail-tlsa-check-exporter), validates SMTP / IMAP server certificates against a TLSA record as a Prometheus exporter. Available as [services.prometheus.exporters.mail-tlsa-check](../../nixos-options/services/prometheus/exporters/mail-tlsa-check.md#servicesprometheusexportersmail-tlsa-checkenable).

- [snowflake-prometheus-exporter](https://github.com/grafana/snowflake-prometheus-exporter), a Prometheus exporter for Snowflake metrics. Available as [services.prometheus.exporters.snowflake](../../nixos-options/services/prometheus/exporters/snowflake.md#servicesprometheusexporterssnowflakeenable).

- [Grist](https://www.getgrist.com/), a powerful spreadsheet alternative. Available as [services.grist](../../nixos-options/services/grist.md#servicesgristenable).

- [Pumpkin](https://pumpkinmc.org/), a Minecraft server implementation written entirely in Rust, focused on performance and configurability. Available as [services.pumpkin](../../nixos-options/services/pumpkin.md#servicespumpkinenable).

- [Falco](https://falco.org), a cloud native runtime security tool that detects unexpected behavior from kernel events through a modern eBPF probe. Available as [services.falco](../../nixos-options/services/falco.md#servicesfalcoenable).

- [feishin](https://github.com/jeffvli/feishin), a modern self-hosted music player. Available as [services.feishin](../../nixos-options/services/feishin.md#servicesfeishinenable).

- [Aurral](https://aurral.org), a Lidarr companion for self-hosted music discovery. Available as [services.aurral](../../nixos-options/services/aurral.md#servicesaurralenable).

- [CastSponsorSkip](https://github.com/gabe565/CastSponsorSkip/), skips YouTube sponsorships (and sometimes ads) on all local Google Cast devices.

- [MinusPod](https://github.com/ttlequals0/MinusPod), a self-hosted server that removes ads from podcasts before you ever hit play. Available as [services.minuspod](../../nixos-options/services/minuspod.md#servicesminuspodenable).

- [Stump](https://www.stumpapp.dev/), a free and open source comics, manga and digital book server with OPDS support. Available as [services.stump](../../nixos-options/services/stump.md#servicesstumpenable).

- [P2Pool](https://github.com/SChernykh/p2pool), a decentralized mining pool for Monero. Available as [services.p2pool](../../nixos-options/services/p2pool.md#servicesp2poolenable).

- [SSTorytime](https://github.com/markburgess/SSTorytime), graph knowledge base on PostgreSQL with an N4L CLI and a small HTTP UI. Available as [services.sstorytime](../../nixos-options/services/sstorytime.md#servicessstorytimeenable).

- [Freescout](https://freescout.net/), a free, open source Helpdesk and shared mailbox. Available as [services.freescout](../../nixos-options/services/freescout.md#servicesfreescoutenable).

- [Elk](https://github.com/elk-zone/elk), a nimble Mastodon web client. Available as [services.elk](../../nixos-options/services/elk.md#serviceselkenable).

- [CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI), a proxy that provides OpenAI/Gemini/Claude/Codex/Grok compatible API interfaces from OAuth-based AI CLI subscriptions. Available as [services.cliproxyapi](../../nixos-options/services/cliproxyapi.md#servicescliproxyapienable).

- [VLC media player](https://www.videolan.org/), a free and open source cross-platform multimedia player. Available as [programs.vlc](../../nixos-options/programs/vlc.md#programsvlcenable).

- [OpenLogi](https://github.com/AprilNEA/OpenLogi), a local-first companion for Logitech HID++ peripherals. Available as [programs.openlogi](../../nixos-options/programs/openlogi.md#programsopenlogienable).

- [Lix TOML remote builders](https://docs.lix.systems/manual/lix/stable/advanced-topics/distributed-builds.html#using-a-toml-configuration), remote builder configuration using lix's TOML format. Available as [lix.buildMachines](../../nixos-options/lix.md#lixbuildmachines). Note: incompatible with `nix.buildMachines`.

- [Forgejo Runner](https://forgejo.org/docs/latest/admin/actions/), a daemon for Forgejo Actions. Available as [services.forgejo-runner](../../nixos-options/services/forgejo-runner.md#servicesforgejo-runnerinstances).

- [Intel Low Power Mode Daemon](https://github.com/intel/intel-lpmd), a daemon that optimizes active idle power on supported Intel CPUs. Available as [services.intel-lpmd](../../nixos-options/services/intel-lpmd.md#servicesintel-lpmdenable).

- [Koito](https://koito.io/), a modern, themeable scrobbler that you can use with any program that scrobbles to a custom ListenBrainz URL. Available as [services.koito](../../nixos-options/services/koito.md#serviceskoitoenable).

- [Pelican Panel](https://pelican.dev), a game server management panel. Available as [services.pelican-panel](../../nixos-options/services/pelican-panel.md#servicespelican-panelenable) and [services.pelican-wings](../../nixos-options/services/pelican-wings.md#servicespelican-wingsenable) (for the control plane).

- [Zapret2](https://github.com/bol-van/zapret2), an extensible DPI bypass program. Available as [services.zapret2](../../nixos-options/services/zapret2.md#serviceszapret2enable).

- [Solaar](https://github.com/pwr-Solaar/Solaar), a program to control logitech devices.

- [Kener](https://kener.ing), a modern, open-source status page application built with Node.js. Available as [services.kener](../../nixos-options/services/kener.md#serviceskenerenable).

- [OpenSearch Dashboards](https://opensearch.org/platform/opensearch-dashboards/), a powerful, open-source visualization tool that you can use to explore, analyze, and understand your data in real time. Available as [services.opensearch-dashboards](../../nixos-options/services/opensearch-dashboards.md#servicesopensearch-dashboardsenable).

- [FlapAlerted](https://github.com/Kioubit/FlapAlerted), detects BGP flapping events and provides statistics based on BGP update messages. Available as [services.flap-alerted](../../nixos-options/services/flap-alerted.md#servicesflap-alertedenable).

- [gocron](https://github.com/flohoss/gocron), a task scheduler with web interface. Available as [services.gocron](../../nixos-options/services/gocron.md#servicesgocronenable).

- [gophernicus](https://github.com/gophernicus/gophernicus), a modern gopher daemon. Available at [services.gophernicus](../../nixos-options/services/gophernicus.md#servicesgophernicusenable).

- [Galene STT](https://github.com/jech/galene-stt), a real-time speech-to-text (subtitling) bot for the Galene videoconferencing server powered by whisper.cpp. Available as [services.galene-stt](../../nixos-options/services/galene-stt.md#servicesgalene-sttenable).

- [GARM](https://github.com/cloudbase/garm), a self-hosted, multi-provider runner manager for GitHub Actions and Gitea Actions. Available as [services.garm](../../nixos-options/services/garm.md#servicesgarmenable).

- [Loops](https://joinloops.org), web application for federated short video sharing. Available at [services.loops-server](../../nixos-options/services/loops-server.md#servicesloops-serverenable).

- [Unpackerr](https://unpackerr.zip), extracts downloads for Radarr, Sonarr, Lidarr, Readarr, and/or a Watch folder. Available as [services.unpackerr](../../nixos-options/services/unpackerr.md#servicesunpackerrenable).

- [ioquake3](https://ioquake3.org), an open-source port of the 3D action shooter Quake 3 Arena. Available as [programs.ioquake3](../../nixos-options/programs/ioquake3.md#programsioquake3enable).

- [Greenlight](https://github.com/bigbluebutton/greenlight), an end-user web interface for the virtual classroom software BigBlueButton. Available as [services.greenlight](../../nixos-options/services/greenlight.md#servicesgreenlightenable).

- [Jellystat](https://github.com/CyferShepard/Jellystat), a free and open-source statistics app for Jellyfin. Available as [services.jellystat](../../nixos-options/services/jellystat.md#servicesjellystatenable).

- [Matrix Authentication Service](https://github.com/element-hq/matrix-authentication-service) is an OAuth2.0 and OpenID Connect provider for Matrix homeservers (such as Synapse). It replaces standard password authentication with modern OpenID Connect flows, and can delegate authentication to upstream OIDC providers. Available as [services.matrix-authentication-service](../../nixos-options/services/matrix-authentication-service.md#servicesmatrix-authentication-serviceenable).

- [phrog](https://github.com/samcday/phrog) - a displaymanager for mobile, made for the phosh project.

- [Krill](https://nlnetlabs.nl/projects/krill/about), RPKI CA and Publication Server written in Rust. Available as [services.krill](../../nixos-options/services/krill.md#serviceskrillenable).

- [odhcpd](https://openwrt.org/docs/techref/odhcpd), OpenWrt's DHCP, DHCPv6 and router advertisement server. Available as [services.odhcpd](../../nixos-options/services/odhcpd.md#servicesodhcpdenable).

- [vellum](https://github.com/greyxp1/vellum) is a live screen annotation overlay for Wayland. Available as [services.vellum](../../nixos-options/services/vellum.md#servicesvellumenable).

- [iocaine](https://git.madhouse-project.org/iocaine/iocaine) is a defense mechanism against unwanted scrapers. Available as [services.iocaine](../../nixos-options/services/iocaine.md#servicesiocaineenable).

- [stash-clipboard](https://github.com/NotAShelf/stash), a Wayland clipboard "manager" with fast persistent history and multi-media support. Available as [services.stash-clipboard](../../nixos-options/services/stash-clipboard.md#servicesstash-clipboardenable).

- [OO7](https://github.com/linux-credentials/oo7) is a desktop-agnostic Secret Service provider. Available as [services.oo7](../../nixos-options/services/oo7.md#servicesoo7enable)

- [rosec](https://github.com/jmylchreest/rosec), a secrets daemon implementing the freedesktop.org Secret Service API with modular backend providers. It can automatically unlock the user's vault on login via PAM. Available as [services.rosec](../../nixos-options/services/rosec.md#servicesrosecenable).

- [Hydra builder](https://github.com/NixOS/hydra), the build agent for Hydra's queue runner. Available as [services.hydra-builder](../../nixos-options/services/hydra-builder.md#serviceshydra-builderenable).

- [NordVPN](https://github.com/NordSecurity/nordvpn-linux), a NordVPN client for linux. Available as [services.nordvpn](../../nixos-options/services/nordvpn.md#servicesnordvpnenable).

- [RNSD](https://reticulum.network/), the Reticulum Network Stack Daemon. It provides a secure and efficient way to communicate over the Reticulum Network. Available as [services.rnsd](../../nixos-options/services/rnsd.md#servicesrnsdenable).

- [LXMD](https://github.com/markqvist/LXMF), a universal, distributed and secure messaging protocol for Reticulum. Available as [services.lxmd](../../nixos-options/services/lxmd.md#serviceslxmdenable).

- [bulwark](https://github.com/bulwarkmail/webmail), a modern, self-hosted webmail client for Stalwart Mail Server. Available as [services.bulwark](../../nixos-options/services/bulwark.md#servicesbulwarkenable).

- [Entropy](https://github.com/ergohaven/entropy), a configurator for programmable keyboards and input devices running Vial-QMK/RMK firmware. Available as [programs.entropy](../../nixos-options/programs/entropy.md#programsentropyenable).

- [Kvrocks](https://kvrocks.apache.org/), a distributed key value NoSQL database compatible with the Redis protocol. Available as [services.kvrocks](../../nixos-options/services/kvrocks.md#serviceskvrocksenable).

- [kvrocks_exporter](https://github.com/RocksLabs/kvrocks_exporter), a Prometheus exporter for Kvrocks metrics. Available as [services.prometheus.exporters.kvrocks](../../nixos-options/services/prometheus/exporters/kvrocks.md#servicesprometheusexporterskvrocksenable).

- [Umbriel](https://docs.noctalia.dev/umbriel/), a Wayland compositor built on wlroots and SceneFX. Available as [programs.umbriel](../../nixos-options/programs/umbriel.md#programsumbrielenable).

- [xtool](https://xtool.sh), a cross-platform Xcode replacement for building and deploying iOS apps. Available as [programs.xtool](../../nixos-options/programs/xtool.md#programsxtoolenable).

- [Rundeck](https://www.rundeck.com), a self-service operations tool. Available as [services.rundeck](../../nixos-options/services/rundeck.md#servicesrundeckenable).

- [yet-another-cloudwatch-exporter](https://github.com/prometheus-community/yet-another-cloudwatch-exporter), a Prometheus exporter for AWS CloudWatch metrics. Available as [services.prometheus.exporters.yace](../../nixos-options/services/prometheus/exporters/yace.md#servicesprometheusexportersyaceenable).

- [qbit-manage](https://github.com/StuffAnThings/qbit_manage), a tool to help manage tedious tasks in qBittorrent and automate them. Available as [services.qbit-manage](../../nixos-options/services/qbit-manage.md#servicesqbit-manageenable).

- [Netbird Relay](https://netbird.io/), a module to relay traffic when a point-to-point connection is not possible.

- [wanderer](https://wanderer.to), a self-hosted trail database. Save your adventures! Available as [services.wanderer](../../nixos-options/services/wanderer.md#serviceswandererenable).

- [ollaya](https://ollaya.dev), a server for local decision models, with an Ollama-style CLI and a TypeSafe-compatible API. Available as [services.ollaya](../../nixos-options/services/ollaya.md#servicesollayaenable).

- [Spotify Soloist](https://developer.spotify.com/documentation/soloist), a headless Spotify Connect client. Available as [services.soloist](../../nixos-options/services/soloist.md#servicessoloistenable).

- [MeshLLM](https://github.com/Mesh-LLM/mesh-llm), which pools spare GPU capacity to run LLMs across machines. Available as [services.mesh-llm](../../nixos-options/services/mesh-llm.md#servicesmesh-llmenable).

- [Vouch Proxy](https://github.com/vouch/vouch-proxy), an SSO and OAuth / OIDC login solution for Nginx using the auth_request module. Available as [services.vouch-proxy](../../nixos-options/services/vouch-proxy.md#servicesvouch-proxyenable).

- [Grimmory](https://grimmory.org/), a self-hosted library for your ebooks, comics, and audiobooks. Available as [services.grimmory](../../nixos-options/services/grimmory.md#servicesgrimmoryenable).

- [Memgraph](https://memgraph.com/), a high performance, in-memory, transactional graph database. Available as [services.memgraph](../../nixos-options/services/memgraph.md#servicesmemgraphenable).
