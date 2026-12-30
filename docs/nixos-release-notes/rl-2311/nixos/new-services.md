---
title: "Release 23.11 (“Tapir”, 2023.11/29): NixOS: New Services"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-23.11-nixos-new-services"
license: "MIT"
part_of: "rl-2311/nixos.md"
---

# Release 23.11 (“Tapir”, 2023.11/29): NixOS: New Services

- [MCHPRS](https://github.com/MCHPR/MCHPRS), a multithreaded Minecraft server built for redstone. Available as [services.mchprs](../../../nixos-options/services/mchprs.md#servicesmchprsenable).

- [acme-dns](https://github.com/joohoi/acme-dns), a limited DNS server to handle ACME DNS challenges easily and securely. Available as [services.acme-dns](../../../nixos-options/services/acme-dns.md#servicesacme-dnsenable).

- [frp](https://github.com/fatedier/frp), a fast reverse proxy to help you expose a local server behind a NAT or firewall to the Internet. Available as `services.frp`.

- [river](https://github.com/riverwm/river), A dynamic tiling wayland compositor. Available as `programs.river`.

- [wayfire](https://wayfire.org), a modular and extensible wayland compositor. Available as [programs.wayfire](../../../nixos-options/programs/wayfire.md#programswayfireenable).

- [mautrix-whatsapp](https://docs.mau.fi/bridges/go/whatsapp/index.html), a Matrix-WhatsApp puppeting bridge. Available as [services.mautrix-whatsapp](../../../nixos-options/services/mautrix-whatsapp.md#servicesmautrix-whatsappenable).

- [hddfancontrol](https://github.com/desbma/hddfancontrol), a service to regulate fan speeds based on hard drive temperature. Available as [services.hddfancontrol](../../../nixos-options/services/hddfancontrol.md#serviceshddfancontrolenable).

- [seatd](https://sr.ht/~kennylevinsen/seatd/), A minimal seat management daemon. Available as [services.seatd](../../../nixos-options/services/seatd.md#servicesseatdenable).

- [GoToSocial](https://gotosocial.org/), an ActivityPub social network server written in Golang. Available as [services.gotosocial](../../../nixos-options/services/gotosocial.md#servicesgotosocialenable).

- [Castopod](https://castopod.org/), an open-source hosting platform made for podcasters who want to engage and interact with their audience. Available as services.castopod.

- [Typesense](https://github.com/typesense/typesense), a fast, typo-tolerant search engine for building delightful search experiences. Available as [services.typesense](../../../nixos-options/services/typesense.md#servicestypesenseenable).

- [NS-USBLoader](https://github.com/developersu/ns-usbloader/), an all-in-one tool for managing Nintendo Switch homebrew. Available as [programs.ns-usbloader](../../../nixos-options/programs/ns-usbloader.md#programsns-usbloaderenable).

- [athens](https://github.com/gomods/athens), a Go module datastore and proxy. Available as [services.athens](../../../nixos-options/services/athens.md#servicesathensenable).

- [Mobilizon](https://joinmobilizon.org/), a Fediverse platform for publishing events. Available as [services.mobilizon](../../../nixos-options/services/mobilizon.md#servicesmobilizonenable).

- [Anuko Time Tracker](https://github.com/anuko/timetracker), a simple, easy to use, open source time tracking system. Available as [services.anuko-time-tracker](../../../nixos-options/services/anuko-time-tracker.md#servicesanuko-time-trackerenable).

- [Prometheus MySQL exporter](https://github.com/prometheus/mysqld_exporter), a MySQL server exporter for Prometheus. Available as [services.prometheus.exporters.mysqld](../../../nixos-options/services/prometheus/exporters/mysqld.md#servicesprometheusexportersmysqldenable).

- [LibreNMS](https://www.librenms.org), a auto-discovering PHP/MySQL/SNMP based network monitoring. Available as [services.librenms](../../../nixos-options/services/librenms.md#serviceslibrenmsenable).

- [Livebook](https://livebook.dev/), an interactive notebook with support for Elixir, graphs, machine learning, and more. Available as [services.livebook](../../../nixos-options/services/livebook.md#serviceslivebookenableuserservice).

- [sitespeed-io](https://sitespeed.io), a tool that can generate metrics such as timings and diagnostics for websites. Available as [services.sitespeed-io](../../../nixos-options/services/sitespeed-io.md#servicessitespeed-ioenable).

- [stalwart-mail](https://stalw.art), an all-in-one email server (SMTP, IMAP, JMAP). Available as `services.stalwart-mail`.

- [tang](https://github.com/latchset/tang), a server for binding data to network presence. Available as [services.tang](../../../nixos-options/services/tang.md#servicestangenable).

- [Jool](https://nicmx.github.io/Jool/en/index.html), a kernelspace NAT64 and SIIT implementation providing translation between IPv4 and IPv6. Available as [networking.jool.enable](../../../nixos-options/networking/jool.md#networkingjoolenable).

- [Home Assistant Satellite](https://github.com/synesthesiam/homeassistant-satellite), a streaming audio satellite for Home Assistant voice pipelines, where you can reuse existing mic and speaker hardware. Available as `services.homeassistant-satellite`.

- [Apache Guacamole](https://guacamole.apache.org/), a cross-platform, clientless remote desktop gateway. Available as [services.guacamole-server](../../../nixos-options/services/guacamole-server.md#servicesguacamole-serverenable) and [services.guacamole-client](../../../nixos-options/services/guacamole-client.md#servicesguacamole-clientenable) services.

- [pgBouncer](https://www.pgbouncer.org), a PostgreSQL connection pooler. Available as [services.pgbouncer](../../../nixos-options/services/pgbouncer.md#servicespgbouncerenable).

- [Goss](https://goss.rocks/), a YAML based serverspec alternative tool for validating a server's configuration. Available as [services.goss](../../../nixos-options/services/goss.md#servicesgossenable).

- [trust-dns](https://trust-dns.org/), a Rust based DNS server built to be safe and secure from the ground up. Available as `services.trust-dns`.

- [osquery](https://www.osquery.io/), a SQL powered operating system instrumentation, monitoring, and analytics. Available as [services.osquery](../../../nixos-options/services/osquery.md#servicesosqueryenable).

- [ebusd](https://ebusd.eu), a daemon for handling communication with eBUS devices connected to a 2-wire bus system ("energy bus" used by numerous heating systems). Available as [services.ebusd](../../../nixos-options/services/ebusd.md#servicesebusdenable).

- [systemd-sysupdate](https://www.freedesktop.org/software/systemd/man/systemd-sysupdate.html), atomically updates the host OS, container images, portable service images or other sources. Available as `systemd.sysupdate`.

- [eris-server](https://codeberg.org/eris/eris-go), an implementation of the Encoding for Robust Immutable Storage (ERIS). Available as `services.eris-server`.

- [forgejo](https://forgejo.org/), a git forge and drop-in replacement for Gitea. Available as [services.forgejo](../../../nixos-options/services/forgejo.md#servicesforgejoenable).

- `hardware/infiniband.nix` adds infiniband subnet manager support using an [opensm](https://github.com/linux-rdma/opensm) systemd-template service, instantiated on card guids. The module also adds kernel modules and cli tooling to help administrators debug and measure performance. Available as [hardware.infiniband.enable](../../../nixos-options/hardware/infiniband.md#hardwareinfinibandenable).

- [zwave-js](https://github.com/zwave-js/zwave-js-server), a small server wrapper around Z-Wave JS to access it via a WebSocket. Available as [services.zwave-js](../../../nixos-options/services/zwave-js.md#serviceszwave-jsenable).

- Honk, a complete ActivityPub server with minimal setup and support costs. Available as services.honk.

- [ferretdb](https://www.ferretdb.io/), an open-source proxy, converting the MongoDB 6.0+ wire protocol queries to PostgreSQL or SQLite. Available as [services.ferretdb](../../../nixos-options/services/ferretdb.md#servicesferretdbenable).

- [MicroBin](https://microbin.eu/), a feature rich, performant and secure text and file sharing web application, a "paste bin". Available as [services.microbin](../../../nixos-options/services/microbin.md#servicesmicrobinenable).

- [NNCP](http://www.nncpgo.org/), nncp-daemon and nncp-caller services. Available as [programs.nncp.settings](../../../nixos-options/programs/nncp.md#programsnncpsettings) and [services.nncp](../../../nixos-options/services/nncp.md#servicesnncpcallerenable).

- [FastNetMon Advanced](https://fastnetmon.com/product-overview/), a commercial high performance DDoS detector and sensor. Available as [services.fastnetmon-advanced](../../../nixos-options/services/fastnetmon-advanced.md#servicesfastnetmon-advancedenable).

- [tuxedo-rs](https://github.com/AaronErhardt/tuxedo-rs), Rust utilities for interacting with hardware from TUXEDO Computers. Available as [hardware.tuxedo-rs](../../../nixos-options/hardware/tuxedo-rs.md#hardwaretuxedo-rsenable).

- [certspotter](https://github.com/SSLMate/certspotter), a certificate transparency log monitor. Available as [services.certspotter](../../../nixos-options/services/certspotter.md#servicescertspotterenable).

- [audiobookshelf](https://github.com/advplyr/audiobookshelf/), a self-hosted audiobook and podcast server. Available as [services.audiobookshelf](../../../nixos-options/services/audiobookshelf.md#servicesaudiobookshelfenable).

- [ZITADEL](https://zitadel.com), a turnkey identity and access management platform. Available as [services.zitadel](../../../nixos-options/services/zitadel.md#serviceszitadelenable).

- [exportarr](https://github.com/onedr0p/exportarr), Prometheus Exporters for Bazarr, Lidarr, Prowlarr, Radarr, Readarr, and Sonarr. Available as [services.prometheus.exporters.exportarr-bazarr](../../../nixos-options/services/prometheus/exporters/exportarr-bazarr.md#servicesprometheusexportersexportarr-bazarrenable)/[services.prometheus.exporters.exportarr-lidarr](../../../nixos-options/services/prometheus/exporters/exportarr-lidarr.md#servicesprometheusexportersexportarr-lidarrenable)/[services.prometheus.exporters.exportarr-prowlarr](../../../nixos-options/services/prometheus/exporters/exportarr-prowlarr.md#servicesprometheusexportersexportarr-prowlarrenable)/[services.prometheus.exporters.exportarr-radarr](../../../nixos-options/services/prometheus/exporters/exportarr-radarr.md#servicesprometheusexportersexportarr-radarrenable)/[services.prometheus.exporters.exportarr-readarr](../../../nixos-options/services/prometheus/exporters/exportarr-readarr.md#servicesprometheusexportersexportarr-readarrenable)/[services.prometheus.exporters.exportarr-sonarr](../../../nixos-options/services/prometheus/exporters/exportarr-sonarr.md#servicesprometheusexportersexportarr-sonarrenable).

- [netclient](https://github.com/gravitl/netclient), an automated WireGuard Management Client. Available as [services.netclient](../../../nixos-options/services/netclient.md#servicesnetclientenable).

- [trunk-ng](https://github.com/ctron/trunk), A fork of `trunk`: Build, bundle & ship your Rust WASM application to the web

- [virt-manager](https://virt-manager.org/), an UI for managing virtual machines in libvirt. Available as [programs.virt-manager](../../../nixos-options/programs/virt-manager.md#programsvirt-managerenable).

- [Soft Serve](https://github.com/charmbracelet/soft-serve), a tasty, self-hostable Git server for the command line. Available as [services.soft-serve](../../../nixos-options/services/soft-serve.md#servicessoft-serveenable).

- [Rosenpass](https://rosenpass.eu/), a service for post-quantum-secure VPNs with WireGuard. Available as [services.rosenpass](../../../nixos-options/services/rosenpass.md#servicesrosenpassenable).

- [c2FmZQ](https://github.com/c2FmZQ/c2FmZQ/), an application that can securely encrypt, store, and share files, including but not limited to pictures and videos. Available as [services.c2fmzq-server](../../../nixos-options/services/c2fmzq-server.md#servicesc2fmzq-serverenable).

- [preload](http://sourceforge.net/projects/preload), a service that makes applications run faster by prefetching binaries and shared objects. Available as `services.preload`.
