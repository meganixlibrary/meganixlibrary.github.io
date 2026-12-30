---
title: "Release 24.05 (“Uakari”, 2024.05/31): New Services"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-24.05-new-services"
license: "MIT"
part_of: "rl-2405.md"
---

# Release 24.05 (“Uakari”, 2024.05/31): New Services

- [Anki Sync Server](https://docs.ankiweb.net/sync-server.html), the official sync server built into recent versions of Anki. Available as [services.anki-sync-server](../../nixos-options/services/anki-sync-server.md#servicesanki-sync-serverenable). The pre-existing `services.ankisyncd` has been marked deprecated and will be dropped after 24.05 due to lack of maintenance of the ankisyncd software.

- [ALVR](https://github.com/alvr-org/alvr), a VR desktop streamer. Available as [programs.alvr](../../nixos-options/programs/alvr.md#programsalvrenable).

- [AppImage](https://appimage.org/), a tool to package desktop applications, now has a `binfmt` option to support running AppImages seamlessly on NixOS. Available as [programs.appimage.binfmt](../../nixos-options/programs/appimage.md#programsappimagebinfmt).

- [armagetronad](https://wiki.armagetronad.org), a mid-2000s 3D lightcycle game widely played at iD Tech Camps. You can define multiple servers using `services.armagetronad.<server>.enable`.

- [BenchExec](https://github.com/sosy-lab/benchexec), a framework for reliable benchmarking and resource measurement, available as [programs.benchexec](../../nixos-options/programs/benchexec.md#programsbenchexecenable), as well as related programs [CPU Energy Meter](https://github.com/sosy-lab/cpu-energy-meter), available as [programs.cpu-energy-meter](../../nixos-options/programs/cpu-energy-meter.md#programscpu-energy-meterenable), and [PQoS Wrapper](https://gitlab.com/sosy-lab/software/pqos-wrapper), available as `programs.pqos-wrapper`.

- [Bluemap](https://bluemap.bluecolored.de/), a 3D minecraft map renderer. Available as [services.bluemap](../../nixos-options/services/bluemap.md#servicesbluemapenable).

- [clatd](https://github.com/toreanderson/clatd), a CLAT / SIIT-DC Edge Relay implementation for Linux.

- [Clevis](https://github.com/latchset/clevis), a pluggable framework for automated decryption, used to unlock encrypted devices in initrd. Available as [boot.initrd.clevis.enable](../../nixos-options/boot/initrd.md#bootinitrdclevisenable).

- [CommaFeed](https://github.com/Athou/commafeed), a Google Reader-inspired self-hosted RSS reader. Available as [services.commafeed](../../nixos-options/services/commafeed.md#servicescommafeedenable).

- [davis](https://github.com/tchapi/davis), a simple CardDav and CalDav server inspired by Baïkal. Available as [services.davis](../../nixos-options/services/davis.md#servicesdavisenable).

- [db-rest](https://github.com/derhuerst/db-rest), a wrapper around Deutsche Bahn's internal API for public transport data. Available as [services.db-rest](../../nixos-options/services/db-rest.md#servicesdb-restenable).

- [dnsproxy](https://github.com/AdguardTeam/dnsproxy), a simple DNS proxy with DoH, DoT, DoQ and DNSCrypt support. Available as [services.dnsproxy](../../nixos-options/services/dnsproxy.md#servicesdnsproxyenable).

- [FCast Receiver](https://fcast.org), an open-source alternative to Chromecast and AirPlay. Available as [programs.fcast-receiver](../../nixos-options/programs/fcast-receiver.md#programsfcast-receiverenable).

- [FileSender](https://filesender.org/), a file sharing software. Available as [services.filesender](../../nixos-options/services/filesender.md#servicesfilesenderenable).

- [Firefly-iii](https://www.firefly-iii.org), a free and open source personal finance manager. Available as [services.firefly-iii](../../nixos-options/services/firefly-iii.md#servicesfirefly-iiienable).

- [Flarum](https://flarum.org/), a delightfully simple discussion platform for your website. Available as [services.flarum](../../nixos-options/services/flarum.md#servicesflarumenable).

- [fritz-exporter](https://github.com/pdreker/fritz_exporter), a Prometheus exporter for extracting metrics from [FRITZ!](https://avm.de/produkte/) devices. Available as [services.prometheus.exporters.fritz](../../nixos-options/services/prometheus/exporters/fritz.md#servicesprometheusexportersfritzenable).

- [GNS3](https://www.gns3.com/), a network software emulator. Available as [services.gns3-server](../../nixos-options/services/gns3-server.md#servicesgns3-serverenable).

- [go-camo](https://github.com/cactus/go-camo), a secure image proxy server. Available as [services.go-camo](../../nixos-options/services/go-camo.md#servicesgo-camoenable).

- [Guix](https://guix.gnu.org), a functional package manager inspired by Nix. Available as [services.guix](../../nixos-options/services/guix.md#servicesguixenable).

- [Handheld Daemon](https://github.com/hhd-dev/hhd), support for gaming handhelds like the Legion Go, ROG Ally, and GPD Win. Available as [services.handheld-daemon](../../nixos-options/services/handheld-daemon.md#serviceshandheld-daemonenable).

- [hebbot](https://github.com/haecker-felix/hebbot), a Matrix bot to generate "This Week in X" like blog posts. Available as [services.hebbot](../../nixos-options/services/hebbot.md#serviceshebbotenable).

- [inadyn](https://github.com/troglobit/inadyn), a Dynamic DNS client with built-in support for multiple providers. Available as [services.inadyn](../../nixos-options/services/inadyn.md#servicesinadynenable).

- [intel-gpu-tools](https://drm.pages.freedesktop.org/igt-gpu-tools), tools for development and testing of the Intel DRM driver. Available as [hardware.intel-gpu-tools](../../nixos-options/hardware/intel-gpu-tools.md#hardwareintel-gpu-toolsenable).

- [isolate](https://github.com/ioi/isolate), a sandbox for securely executing untrusted programs. Available as [security.isolate](../../nixos-options/security/isolate.md#securityisolateenable).

- [Jottacloud Command-line Tool](https://docs.jottacloud.com/en/articles/1436834-jottacloud-command-line-tool), a CLI for the [Jottacloud](https://jottacloud.com/) cloud storage provider. Available as [services.jotta-cli](../../nixos-options/services/jotta-cli.md#servicesjotta-clienable).

- [keto](https://www.ory.sh/keto/), a permission & access control server, the first open source implementation of [*Zanzibar: Google's Consistent, Global Authorization System*](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/).

- [manticoresearch](https://manticoresearch.com), easy to use open source fast database for search. Available as [services.manticore](../../nixos-options/services/manticore.md#servicesmanticoreenable).

- [maubot](https://github.com/maubot/maubot), a plugin-based Matrix bot framework. Available as [services.maubot](../../nixos-options/services/maubot.md#servicesmaubotenable).

- [mautrix-meta](https://github.com/mautrix/meta), a Matrix \<-> Facebook and Matrix \<-> Instagram hybrid puppeting/relaybot bridge. Available as services.mautrix-meta.

- [mautrix-signal](https://github.com/mautrix/signal), a Matrix-Signal puppeting bridge. Available as [services.mautrix-signal](../../nixos-options/services/mautrix-signal.md#servicesmautrix-signalenable).

- [Mealie](https://nightly.mealie.io/), a self-hosted recipe manager and meal planner with a RestAPI backend and a reactive frontend application built in NuxtJS for a pleasant user experience for the whole family. Available as [services.mealie](../../nixos-options/services/mealie.md#servicesmealieenable).

- [MollySocket](https://github.com/mollyim/mollysocket) which allows getting Signal notifications via UnifiedPush.

- [microsocks](https://github.com/rofl0r/microsocks), a tiny, portable SOCKS5 server with very moderate resource usage. Available as [services.microsocks](../../nixos-options/services/microsocks.md#servicesmicrosocksenable).

- [Mihomo](https://github.com/MetaCubeX/mihomo/tree/Alpha), a rule-based proxy in Go. Available as [services.mihomo.enable](../../nixos-options/services/mihomo.md#servicesmihomoenable).

- [Monado](https://monado.freedesktop.org/), an open source XR runtime. Available as [services.monado](../../nixos-options/services/monado.md#servicesmonadoenable).

- [Netbird](https://netbird.io), an open-source VPN management platform, now has a self-hosted management server. Available as [services.netbird.server](../../nixos-options/services/netbird.md#servicesnetbirdserverenable).

- [nh](https://github.com/nix-community/nh), yet another Nix CLI helper. Available as [programs.nh](../../nixos-options/programs/nh.md#programsnhenable).

- [oink](https://github.com/rlado/oink), a dynamic DNS client for Porkbun. Available as [services.oink](../../nixos-options/services/oink.md#servicesoinkenable).

- [ollama](https://ollama.ai), server for running large language models locally.

- [nextjs-ollama-llm-ui](https://github.com/jakobhoeg/nextjs-ollama-llm-ui), light-weight frontend server to chat with Ollama models through a web app.

- [ownCloud Infinite Scale Stack](https://owncloud.com/infinite-scale-4-0/), a modern and scalable rewrite of ownCloud.

- [PhotonVision](https://photonvision.org/), a free, fast, and easy-to-use computer vision solution for the FIRST® Robotics Competition.

- [ping_exporter](https://github.com/czerwonk/ping_exporter), a Prometheus exporter for ICMP echo requests. Available as [services.prometheus.exporters.ping](../../nixos-options/services/prometheus/exporters/ping.md#servicesprometheusexporterspingenable).

- [Pretix](https://pretix.eu/about/en/), an open source ticketing software for events. Available as [services.pretix](../../nixos-options/services/pretix.md#servicespretixenable).

- [pretalx](https://github.com/pretalx/pretalx), a conference planning tool. Available as [services.pretalx](../../nixos-options/services/pretalx.md#servicespretalxenable).

- [private-gpt](https://github.com/zylon-ai/private-gpt), a service to interact with your documents using the power of LLMs, 100% privately, no data leaks.

- [Prometheus DNSSEC Exporter](https://github.com/chrj/prometheus-dnssec-exporter): check for validity and expiration in DNSSEC signatures and expose metrics for Prometheus. Available as [services.prometheus.exporters.dnssec](../../nixos-options/services/prometheus/exporters/dnssec.md#servicesprometheusexportersdnssecenable).

- [prometheus-nats-exporter](https://github.com/nats-io/prometheus-nats-exporter), a Prometheus exporter for NATS. Available as [services.prometheus.exporters.nats](../../nixos-options/services/prometheus/exporters/nats.md#servicesprometheusexportersnatsenable).

- [pyLoad](https://pyload.net/), a FOSS download manager written in Python. Available as `services.pyload`.

- [Python Matter Server](https://github.com/home-assistant-libs/python-matter-server), a Matter Controller Server exposing websocket connections for use with other services, notably Home Assistant. Available as [services.matter-server](../../nixos-options/services/matter-server.md#servicesmatter-serverenable).

- [RustDesk](https://rustdesk.com), a full-featured open source remote control alternative for self-hosting and security with minimal configuration. Alternative to TeamViewer. Available as [services.rustdesk-server](../../nixos-options/services/rustdesk-server.md#servicesrustdesk-serverenable).

- [ryzen-monitor-ng](https://github.com/mann1x/ryzen_monitor_ng), a desktop AMD CPU power monitor and controller, similar to Ryzen Master but for Linux. Available as [programs.ryzen-monitor-ng](../../nixos-options/programs/ryzen-monitor-ng.md#programsryzen-monitor-ngenable).

- [ryzen-smu](https://gitlab.com/leogx9r/ryzen_smu), Linux kernel driver to expose the SMU (System Management Unit) for certain AMD Ryzen Processors. Includes the userspace program `monitor_cpu`. Available at [hardware.cpu.amd.ryzen-smu](../../nixos-options/hardware/cpu.md#hardwarecpuamdryzen-smuenable).

- [Scrutiny](https://github.com/AnalogJ/scrutiny), a S.M.A.R.T monitoring tool for hard disks with a web frontend. Available as [services.scrutiny](../../nixos-options/services/scrutiny.md#servicesscrutinyenable).

- [SimpleSAMLphp](https://simplesamlphp.org/), an application written in native PHP that deals with authentication (SQL, .htpasswd, YubiKey, LDAP, PAPI, Radius). Available as `services.simplesamlphp`.

- `systemd`'s `gateway`, `upload`, and `remote` services, which provide ways of sending journals across the network. Enable using [services.journald.gateway](../../nixos-options/services/journald.md#servicesjournaldgatewayenable), [services.journald.upload](../../nixos-options/services/journald.md#servicesjournalduploadenable), and [services.journald.remote](../../nixos-options/services/journald.md#servicesjournaldremoteenable).

- [systemd-lock-handler](https://git.sr.ht/~whynothugo/systemd-lock-handler/), a bridge between logind D-Bus events and systemd targets. Available as [services.systemd-lock-handler.enable](../../nixos-options/services/systemd-lock-handler.md#servicessystemd-lock-handlerenable).

- [rspamd-trainer](https://gitlab.com/onlime/rspamd-trainer), script triggered by a helper which reads mails from a specific mail inbox and feeds them into rspamd for spam/ham training.

- [Sunshine](https://app.lizardbyte.dev/Sunshine), a self-hosted game stream host for Moonlight. Available as [services.sunshine](../../nixos-options/services/sunshine.md#servicessunshineenable).

- [Suwayomi Server](https://github.com/Suwayomi/Suwayomi-Server), a free and open source manga reader server that runs extensions built for [Tachiyomi](https://tachiyomi.org). Available as [services.suwayomi-server](../../nixos-options/services/suwayomi-server.md#servicessuwayomi-serverenable).

- [TigerBeetle](https://tigerbeetle.com/), a distributed financial accounting database designed for mission critical safety and performance. Available as [services.tigerbeetle](../../nixos-options/services/tigerbeetle.md#servicestigerbeetleenable).

- [transfer-sh](https://github.com/dutchcoders/transfer.sh), a tool that supports easy and fast file sharing from the command-line. Available as [services.transfer-sh](../../nixos-options/services/transfer-sh.md#servicestransfer-shenable).

- [TuxClocker](https://github.com/Lurkki14/tuxclocker), a hardware control and monitoring program. Available as [programs.tuxclocker](../../nixos-options/programs/tuxclocker.md#programstuxclockerenable).

- [Uni-Sync](https://github.com/EightB1ts/uni-sync), a synchronization tool for Lian Li Uni Controllers. Available as [hardware.uni-sync](../../nixos-options/hardware/uni-sync.md#hardwareuni-syncenable).

- [wastebin](https://github.com/matze/wastebin), a pastebin server written in rust. Available as [services.wastebin](../../nixos-options/services/wastebin.md#serviceswastebinenable).

- [watchdogd](https://troglobit.com/projects/watchdogd/), a system and process supervisor using watchdog timers. Available as [services.watchdogd](../../nixos-options/services/watchdogd.md#serviceswatchdogdenable).

- [WiVRn](https://github.com/Meumeu/WiVRn), an OpenXR streaming application. Available as [services.wivrn](../../nixos-options/services/wivrn.md#serviceswivrnenable).

- [Workout-tracker](https://github.com/jovandeginste/workout-tracker), a workout tracking web application for personal use.

- [wyoming-satellite](https://github.com/rhasspy/wyoming-satellite), a voice assistant satellite for Home Assistant using the Wyoming protocol. Available as [services.wyoming.satellite](../../nixos-options/services/wyoming.md#serviceswyomingsatelliteenable).

- [xdg-terminal-exec](https://github.com/Vladimir-csp/xdg-terminal-exec), the proposed Default Terminal Execution Specification.

- Convenience options for `amdgpu`, open source driver for Radeon cards, is now available under `hardware.amdgpu`.

- [ydotool](https://github.com/ReimuNotMoe/ydotool), a generic command-line automation tool now has a module. Available as [programs.ydotool](../../nixos-options/programs/ydotool.md#programsydotoolenable).

- [your_spotify](https://github.com/Yooooomi/your_spotify), a self hosted Spotify tracking dashboard. Available as [services.your_spotify](../../nixos-options/services/your_spotify.md#servicesyour_spotifyenable)

- [RKE2](https://github.com/rancher/rke2), also known as RKE Government, is Rancher's next-generation Kubernetes distribution. Available as [services.rke2](../../nixos-options/services/rke2.md#servicesrke2enable).
