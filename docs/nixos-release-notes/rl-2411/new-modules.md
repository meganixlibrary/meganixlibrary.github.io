---
title: "Release 24.11 (“Vicuña”, 2024.11/28): New Modules"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-24.11-new-modules"
license: "MIT"
part_of: "rl-2411.md"
---

# Release 24.11 (“Vicuña”, 2024.11/28): New Modules

- [hardware.block](https://nixos.org/manual/nixos/stable/options.html#hardware-block.defaultScheduler) allows configuration of I/O schedulers for block devices.

- [KMonad](https://github.com/kmonad/kmonad), an advanced keyboard remapping utility. Available as [services.kmonad](../../nixos-options/services/kmonad.md#serviceskmonadenable).

- [Coral](https://coral.ai/), hardware support for Coral.ai Edge TPU devices. Available as [hardware.coral.usb.enable](../../nixos-options/hardware/coral.md#hardwarecoralusbenable) and [hardware.coral.pcie.enable](../../nixos-options/hardware/coral.md#hardwarecoralpcieenable).

- [Cyrus IMAP](https://github.com/cyrusimap/cyrus-imapd), an email, contacts and calendar server. Available as [services.cyrus-imap](../../nixos-options/services/cyrus-imap.md#servicescyrus-imapenable) service.

- [TaskChampion Sync-Server](https://github.com/GothenburgBitFactory/taskchampion-sync-server), a [Taskwarrior 3](https://taskwarrior.org/docs/upgrade-3/) sync server. Available as [services.taskchampion-sync-server](../../nixos-options/services/taskchampion-sync-server.md#servicestaskchampion-sync-serverenable).

- [FlareSolverr](https://github.com/FlareSolverr/FlareSolverr), a proxy server to bypass Cloudflare protection. Available as [services.flaresolverr](../../nixos-options/services/flaresolverr.md#servicesflaresolverrenable).

- [Whisparr](https://wiki.servarr.com/en/whisparr), an adult movie collection manager for Usenet and BitTorrent users. Available as [services.whisparr](../../nixos-options/services/whisparr.md#serviceswhisparrenable).

- [Gancio](https://gancio.org/), a shared agenda for local communities. Available as [services.gancio](../../nixos-options/services/gancio.md#servicesgancioenable).

- [Goatcounter](https://www.goatcounter.com/), an easy web analytics platform with no tracking of personal data. Available as [services.goatcounter](../../nixos-options/services/goatcounter.md#servicesgoatcounterenable).

- [Privatebin](https://github.com/PrivateBin/PrivateBin/), a minimalist, open source online pastebin where the server has zero knowledge of pasted data. Available as [services.privatebin](../../nixos-options/services/privatebin.md#servicesprivatebinenable).

- [UWSM](https://github.com/Vladimir-csp/uwsm), a wayland session manager to wrap Wayland compositors into useful systemd units such as `graphical-session.target`. Available as [programs.uwsm](../../nixos-options/programs/uwsm.md#programsuwsmenable).

- [Open-WebUI](https://github.com/open-webui/open-webui), a user-friendly WebUI for LLMs. Available as [services.open-webui](../../nixos-options/services/open-webui.md#servicesopen-webuienable).

- [Quickwit](https://quickwit.io), a sub-second search & analytics engine on cloud storage. Available as [services.quickwit](../../nixos-options/services/quickwit.md#servicesquickwitenable).

- [Userborn](https://github.com/nikstur/userborn), a service for declarative user management. This can be used instead of the `update-users-groups.pl` Perl script and/or systemd-sysusers. This is now recommended over systemd-sysusers to achieve a system without Perl, as it can create normal users and change passwords. Available as [services.userborn](../../nixos-options/services/userborn.md#servicesuserbornenable).

- [g810-led](https://github.com/MatMoul/g810-led), a LED controller for Logitech G keyboards. Available as [services.g810-led](../../nixos-options/services/g810-led.md#servicesg810-ledenable).

- [Hatsu](https://github.com/importantimport/hatsu), a self-hosted bridge that interacts with Fediverse on behalf of your static site. Available as [services.hatsu](../../nixos-options/services/hatsu.md#serviceshatsuenable).

- [Soteria](https://github.com/ImVaskel/soteria), a polkit authentication agent to handle elevated prompts for any desktop environment. Normally this should only be used on DEs or WMs that do not provide a graphical polkit frontend on their own. Available as [`security.soteria`](../../nixos-options/security/soteria.md#securitysoteriaenable).

- [Flood](https://flood.js.org/), a beautiful WebUI for various torrent clients. Available as [services.flood](../../nixos-options/services/flood.md#servicesfloodenable).

- [Niri](https://github.com/YaLTeR/niri), a scrollable-tiling Wayland compositor. Available as [programs.niri](../../nixos-options/programs/niri.md#programsnirienable).

- [Firefly-iii Data Importer](https://github.com/firefly-iii/data-importer), a data importer for Firefly-III. Available as [services.firefly-iii-data-importer](../../nixos-options/services/firefly-iii-data-importer.md#servicesfirefly-iii-data-importerenable).

- [Dashy](https://dashy.to), an open source, highly customizable, easy to use, privacy-respecting dashboard app. Available as `services.dashy`.

- \[QGroundControl\], a ground station support and configuration manager for the PX4 and APM Flight Stacks. Available as [programs.qgroundcontrol](../../nixos-options/programs/qgroundcontrol.md#programsqgroundcontrolenable).

- [Eintopf](https://eintopf.info), a community event and calendar web application. Available as `services.eintopf`.

- [`pay-respects`](https://codeberg.org/iff/pay-respects), a terminal command correction program, alternative to `thefuck`, written in Rust. Available as `programs.pay-respects`.

- [Radicle](https://radicle.dev), an open source, peer-to-peer code collaboration stack built on Git. Available as [services.radicle](../../nixos-options/services/radicle.md#servicesradicleenable).

- [Ordinal](https://github.com/snu-sf/Ordinal), A library for ordinal numbers in the Coq proof assistant.

- [ddns-updater](https://github.com/qdm12/ddns-updater), a service with a WebUI to update DNS records periodically for many providers. Available as [services.ddns-updater](../../nixos-options/services/ddns-updater.md#servicesddns-updaterenable).

- [Immersed](https://immersed.com/), a closed-source coworking platform. Available as [programs.immersed](../../nixos-options/programs/immersed.md#programsimmersedenable).

- [HomeBox](https://github.com/sysadminsmedia/homebox), an inventory and organization system built for the home user. Available as [services.homebox](../../nixos-options/services/homebox.md#serviceshomeboxenable).

- [evremap](https://github.com/wez/evremap), a keyboard input remapper for Linux/Wayland systems. Available as `services.evremap`.

- [matrix-hookshot](https://matrix-org.github.io/matrix-hookshot), a Matrix bot for connecting to external services. Available as [services.matrix-hookshot](../../nixos-options/services/matrix-hookshot.md#servicesmatrix-hookshotenable).

- [Renovate](https://github.com/renovatebot/renovate), a dependency updating tool for various Git forges and language ecosystems. Available as [services.renovate](../../nixos-options/services/renovate.md#servicesrenovateenable).

- [Music Assistant](https://music-assistant.io/), a music library manager for your offline and online music sources that can stream to a wide range of supported players. Available as [services.music-assistant](../../nixos-options/services/music-assistant.md#servicesmusic-assistantenable).

- [zeronsd](https://github.com/zerotier/zeronsd), a DNS server for ZeroTier users. Available with [services.zeronsd.servedNetworks](../../nixos-options/services/zeronsd.md#serviceszeronsdservednetworks).

- [Collabora Online](https://www.collaboraonline.com/), a collaborative online office suite based on LibreOffice technology. Available as [services.collabora-online](../../nixos-options/services/collabora-online.md#servicescollabora-onlineenable).

- [wg-access-server](https://github.com/freifunkMUC/wg-access-server/), an all-in-one WireGuard VPN solution with a WebUI for connecting devices. Available as `services.wg-access-server`.

- [Pingvin Share](https://github.com/stonith404/pingvin-share), a self-hosted file sharing platform and an alternative for WeTransfer. Available as `services.pingvin-share`.

- [Envision](https://gitlab.com/gabmus/envision), a UI for building, configuring and running Monado, the open source OpenXR runtime. Available as `programs.envision`.

- [Localsend](https://localsend.org/), an open source cross-platform alternative to AirDrop. Available as [programs.localsend](../../nixos-options/programs/localsend.md#programslocalsendenable).

- [Gatus](https://github.com/TwiN/gatus), an automated developer-oriented status page. Available as [services.gatus](../../nixos-options/services/gatus.md#servicesgatusenable).

- [cryptpad](https://cryptpad.org/), a privacy-oriented collaborative office suite, has been added back. Available as [services.cryptpad](../../nixos-options/services/cryptpad.md#servicescryptpadenable).

- [realm](https://github.com/zhboner/realm), a simple, high performance relay server written in Rust. Available as [services.realm](../../nixos-options/services/realm.md#servicesrealmenable).

- [Gotenberg](https://gotenberg.dev), an API server for converting files to PDFs that can be used alongside Paperless-ngx. Available as [services.gotenberg](../../nixos-options/services/gotenberg.md#servicesgotenbergenable).

- [Suricata](https://suricata.io/), a free and open source, mature, fast and robust network threat detection engine. Available as [services.suricata](../../nixos-options/services/suricata.md#servicessuricataenable).

- [Playerctld](https://github.com/altdesktop/playerctl), a daemon to track media player activity. Available as [services.playerctld](../../nixos-options/services/playerctld.md#servicesplayerctldenable).

- [Glance](https://github.com/glanceapp/glance), a self-hosted dashboard that puts all your feeds in one place. Available as [services.glance](../../nixos-options/services/glance.md#servicesglanceenable).

- [Apache Tika](https://github.com/apache/tika), a toolkit that detects and extracts metadata and text from over a thousand different file types. Available as [services.tika](../../nixos-options/services/tika.md#servicestikaenable).

- [Misskey](https://misskey-hub.net/en/), an interplanetary microblogging platform. Available as [services.misskey](../../nixos-options/services/misskey.md#servicesmisskeyenable).

- [Improved File Manager (IFM)](https://github.com/misterunknown/ifm), a single-file web-based file manager. Available as [services.ifm](../../nixos-options/services/ifm.md#servicesifmenable).

- [OpenGFW](https://github.com/apernet/OpenGFW), an implementation of the Great Firewall on Linux. Available as `services.opengfw`.

- [Rathole](https://github.com/rapiz1/rathole), a lightweight and high-performance reverse proxy for NAT traversal. Available as [services.rathole](../../nixos-options/services/rathole.md#servicesratholeenable).

- [Proton Mail bridge](https://proton.me/mail/bridge), a desktop application that runs in the background, encrypting and decrypting messages as they enter and leave your computer. Available as [services.protonmail-bridge](../../nixos-options/services/protonmail-bridge.md#servicesprotonmail-bridgeenable).

- [chromadb](https://www.trychroma.com/), an open-source AI application database with batteries included. Available as [services.chromadb](../../nixos-options/services/chromadb.md#serviceschromadbenable).

- [bitmagnet](https://bitmagnet.io/), a self-hosted BitTorrent indexer, DHT crawler, content classifier and torrent search engine with WebUI, GraphQL API and Servarr stack integration. Available as [services.bitmagnet](../../nixos-options/services/bitmagnet.md#servicesbitmagnetenable).

- [Wakapi](https://wakapi.dev/), a time tracking software for programmers. Available as [services.wakapi](../../nixos-options/services/wakapi.md#serviceswakapienable).

- [foot](https://codeberg.org/dnkl/foot), a fast, lightweight and minimalistic Wayland terminal emulator. Available as [programs.foot](../../nixos-options/programs/foot.md#programsfootenable).

- [ToDesk](https://www.todesk.com/linux.html), a remote desktop application. Available as [services.todesk](../../nixos-options/services/todesk.md#servicestodeskenable).

- [Dependency Track](https://dependencytrack.org/), an intelligent Component Analysis platform that allows organizations to identify and reduce risk in the software supply chain. Available as [services.dependency-track](../../nixos-options/services/dependency-track.md#servicesdependency-trackenable).

- [Immich](https://github.com/immich-app/immich), a self-hosted photo and video backup solution. Available as [services.immich](../../nixos-options/services/immich.md#servicesimmichenable).

- [saunafs](https://saunafs.com), a distributed POSIX file system. Available as `services.saunafs`.

- [obs-studio](https://obsproject.com/), a free and open source software for video recording and live streaming. Available as [programs.obs-studio](../../nixos-options/programs/obs-studio.md#programsobs-studioenable).

- [Veilid](https://veilid.com), a privacy-focused, headless server for data sharing and messaging on a peer-to-peer network. Available as [services.veilid](../../nixos-options/services/veilid.md#servicesveilidenable).

- [Fedimint](https://github.com/fedimint/fedimint), a module based system for building federated applications (Federated E-Cash Mint). Available as [services.fedimintd](../../nixos-options/services/fedimintd.md#servicesfedimintd-1).

- [tiny-dfr](https://github.com/WhatAmISupposedToPutHere/tiny-dfr), a dynamic function row daemon for the Touch Bar found on some Apple laptops. Available as [hardware.apple.touchBar.enable](../../nixos-options/hardware/apple.md#hardwareappletouchbarenable).

- [Swapspace](https://github.com/Tookmund/Swapspace), a dynamic swap space manager that turns your unused free space into swap automatically. Available as [services.swapspace](../../nixos-options/services/swapspace.md#servicesswapspaceenable).

- [Zapret](https://github.com/bol-van/zapret), a DPI bypass tool. Available as [services.zapret](../../nixos-options/services/zapret.md#serviceszapretenable).

- [Glances](https://github.com/nicolargo/glances), an open-source system cross-platform monitoring tool. Available as `services.glances`.
