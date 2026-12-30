---
title: "Release 26.11 (\"Zokor\", 2026.12/03): Backward Incompatibilities"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-26.11-incompatibilities"
license: "MIT"
part_of: "rl-2611.md"
---

# Release 26.11 ("Zokor", 2026.12/03): Backward Incompatibilities

- Nixpkgs no longer includes the Python package `garth`. Garmin changed its authentication flow, breaking new logins, and [upstream no longer maintains Garth](https://github.com/matin/garth#readme). Existing sessions can continue to work until their tokens expire.

- Aurral upgrades from 2.x to 3.0.1. Before upgrading, run Aurral 2.13.0 against the existing data directory and wait for its database migrations to finish. On NixOS 26.05, use `services.aurral.package = pkgs.aurral_213;` after updating to a revision that provides `aurral_213`. If you use `AUTH_PASSWORD`, create an administrator account in the web interface before upgrading; Aurral 3 no longer reads `AUTH_USER` or `AUTH_PASSWORD`. Aurral 3 uses the official Lidarr plugin to download albums through Lidarr. To install it declaratively, set `services.aurral.plugins = [ pkgs.aurralPlugins.lidarr ];`. Read the [upstream upgrade notes](https://github.com/lklynet/aurral/releases/tag/v3.0.0) for other breaking changes.

- `easytier` has been updated to 2.7.0 and is stricter about its configuration:

  - [`services.easytier.instances.<name>.configServer`](../../nixos-options/services/easytier.md#serviceseasytierinstancesnameconfigserver) requires a full URL such as `udp://example.com:22020/<token>`; the bare `<token>` shorthand for the official server was removed.
  - The WireGuard portal no longer accepts `client_cidr` or `wg://host:port/CIDR`. Set `wireguard_private_key` and list the clients under `vpn_portal_config.clients` with a `virtual_ip` each.
  - Unknown keys in the `[flags]` table are rejected instead of being ignored, so a stale flag now stops the instance with `failed to parse flags` ([upstream #2670](https://github.com/EasyTier/EasyTier/issues/2670)).

- `immich-public-proxy` has been updated to 4.x, which requires Immich 3.0.0 or newer and no longer reads some old config keys. Check [`services.immich-public-proxy.settings`](../../nixos-options/services/immich-public-proxy.md#servicesimmich-public-proxysettings) against the [upstream upgrade notes](https://docs.ipp.nz/upgrading#upgrading-to-4-0).

- `services.music-assistant` no longer ships the service API credentials that upstream bundles only in its official release builds. Providers that rely on them (`spotify`, `qobuz`, `apple_music`, `theaudiodb`, `fanarttv`) no longer work out of the box. Register your own credentials and pass them through `MASS_APP_VAR_*` environment variables or a `MASS_APP_VARS_FILE` JSON file, as described in [`services.music-assistant.providers`](../../nixos-options/services/music-assistant.md#servicesmusic-assistantproviders). The credentials are not covered by the Apache-2.0 license of the source code and may not be redistributed; see the [upstream NOTICE](https://github.com/music-assistant/server/blob/5456607e50f70fe7b5d9446d6909121c8487f952/NOTICE).

- `arsenik` has been renamed to `kanata-config-aekeynox` and updated to 0.4.0, following the upstream repository. `services.arsenik` has been replaced by [`services.kanata-config-aekeynox`](../../nixos-options/services/kanata-config-aekeynox.md#serviceskanata-config-aekeynoxenable), whose options follow the sections of upstream's `kanata.kbd`; existing configurations must be migrated by hand.

- [`services.freshrss`](../../nixos-options/services/freshrss.md#servicesfreshrssenable) blocks feeds on local and private networks, such as `127.0.0.1`, LAN or NAT64 addresses, by default since `freshrss` 1.30.0. Allow self-hosted feeds, for example from RSS-Bridge, with [`services.freshrss.internalHostAllowlist`](../../nixos-options/services/freshrss.md#servicesfreshrssinternalhostallowlist) or under *System configuration* in the web UI.

- `services.prosody.muc.*.roomDefaultPublic` now defaults to `false` instead of `true` to match the upstream Prosody default (`muc_room_default_public`). Newly created MUC rooms will no longer be publicly listed by default unless explicitly configured. Set `roomDefaultPublic = true;` on your MUC component(s) to restore the previous behavior.

- `stirling-pdf` has been updated to 3.1.0. The default server build retains built-in login and additional features, which include code under the [Stirling PDF User License](https://github.com/Stirling-Tools/Stirling-PDF/blob/v3.1.0/app/proprietary/LICENSE). Its package metadata now marks this build unfree, so users must allow unfree packages and review the upstream terms. Users who want the MIT-only build can set `services.stirling-pdf.package = pkgs.stirling-pdf-free;`. That build has no built-in login; restrict access through another trusted authentication layer before exposing it to other users.

- `services.autobrr.secretFile` has been removed, as autobrr no longer uses a session secret since version 1.82.0. Remove the option from your configuration.

- [`services.litellm`](../../nixos-options/services/litellm.md#serviceslitellmenable) fails to start without a master key since `litellm` 1.104.0, which refuses to serve unauthenticated requests. Set `LITELLM_MASTER_KEY` through [`services.litellm.environmentFile`](../../nixos-options/services/litellm.md#serviceslitellmenvironmentfile).

- Artalk has been updated to 2.10.0. Its default configuration and data directory discovery changed; see the [upstream migration guide](https://artalk.js.org/en/guide/releases/v2.10.0.html) when invoking `artalk` directly. The `services.artalk` module is unaffected.

- `services.opentelemetry-collector.validateConfigFile` now defaults to `true` when the configuration comes from `services.opentelemetry-collector.settings`, so that configuration is validated at build time. It previously defaulted to `isStorePath configFile`, which is `false` whenever `settings` is used, so the validation never applied to that case.

  Configurations that reference confmap providers such as `${file:/path}` or `${env:VAR}` for secrets will now fail to build, because `otelcol validate` resolves those references and the files are not available in the build sandbox. Set `services.opentelemetry-collector.validateConfigOverrides` to override the affected properties for validation only, for example `[ "extensions::bearertokenauth::token=stub" ]`, or set `services.opentelemetry-collector.validateConfigFile = false` to opt out.

- LaSuite Docs has been upgraded to 6.x. The collaboration server has been replaced by a new component. Before rolling out the update, read the guide on how to [migrate the data](https://github.com/suitenumerique/docs/blob/v6.0.0/UPGRADE.md) and the [options' docs in the NixOS manual](../../nixos-options/services/lasuite-docs.md#serviceslasuite-docsyhubsettings).

- Canaille has been updated to 0.4.0. [The release notes mention migration warnings](https://gitlab.com/yaal/canaille/-/blob/0.4.0/CHANGES.rst?ref_type=tags#040---2026-10-28).

- Grafana with declarative plugins (`services.grafana.declarativePlugins`) no longer includes default data-sources as these were split out into apps. Make sure to add `grafanaPlugins.tempo`, `grafanaPlugins.prometheus`, `grafanaPlugins.jaeger` & `grafanaPlugins.loki` as needed.

  Users not using declarative plugins are not affected since Grafana installs those into the default plugin-path that is used unless declarative plugins are used.

- `boot.vesa` has been removed. It was deprecated in 2020 because Xorg now works better with kernel modesetting. If you still need the legacy VESA 800x600 fallback, set `boot.kernelParams = [ "vga=0x317" "nomodeset" ];` directly.

- `services.gitea-actions-runner` is no longer compatible with the `pkgs.forgejo-runner` executable. Migrate to `services.forgejo-runner`.

- `security.acme` now uses `lego` 5.x. Existing ACME account state is migrated automatically. If you pass raw `lego` flags through `security.acme.*.extraLegoFlags`, `security.acme.*.extraLegoRunFlags`, or `security.acme.*.extraLegoRenewFlags`, update them for the `lego` 5.x CLI. In particular, `lego renew` has been replaced by the renewal mode of `lego run`. The certificate identifiers formed by `domain` and `extraDomainNames` must be unique and canonical to avoid repeated renewals. Use IDNA A-labels for internationalized domain names and RFC 5952 notation for IPv6 addresses. The `security.acme.*.dnsPropagationCheck` option has been split into two options:

  - `security.acme.*.dnsAuthoritativePropagationCheck` checks propagation by querying the zone's authoritative nameservers directly.
  - `security.acme.*.dnsRecursivePropagationCheck` checks propagation through recursive DNS resolvers, which may return cached records until their TTL expires. This option is disabled by default. Users who previously disabled `dnsPropagationCheck` should review which checks they want to disable and configure the corresponding new options. Disabling both preserves the previous behavior.

- `security.acme.*.accountKeyType` is now a separate option that specifies the key type used for the ACME account, rather than reusing `seurity.acme.*.keyType`. If you previously modified `security.acme.*.keyType`, you should also set `security.acme.*.accountKeyType` to the same value to ensure that the existing ACME account continues to be used. Users who have configured a CAA DNS record with an explicit `accountUri` tag are only affected, if they previously set `security.acme.*.keyType` to a custom value. To avoid any issues, you can either update the CAA record or set `security.acme.*.accountKeyType` to the value previously configured for `security.acme.*.keyType`.

- The default value of `security.acme.*.keyType` has changed from `ec256` to `ec384`. This regenerates all ACME certificates and their associated keys. The account key retains the `ec256` default. If you use DANE, update your TLSA records to match the newly generated certificates.

- `authentik` has been updated to 2026.5.3, which changes the default listen address from `0.0.0.0` to `[::]`. IPv4-only deployments might need to adjust their listen settings. Deployments running the server and worker in the same network namespace must also set at least the worker `AUTHENTIK_LISTEN__HTTP` address so that the server and worker do not bind to the same address.

- `nfs-ganesha` has been updated to 15.9. Support for the 9P file system has been removed in 15.9.

- `podman` has been updated to Podman 6.

  - BoltDB support was dropped. Podman has been automatically migrating to SQLite since 5.8.0 on system reboots.

  - `iptables` support was dropped; Podman now unconditionally uses its `nftables` backend. This has the side effect that DNS in custom networks no longer works for rootful containers without a corresponding firewall rule when using the `iptables` or `nftables` firewall backend. The `firewalld` backend is not affected. `virtualisation.podman.dns` has been introduced to allow DNS traffic configuration. Network interfaces whose names start with `podman` are allowed by default. If you have custom podman networks with non-default interface names, add them to `virtualisation.podman.dns.interfaces`.

  - `netavark` is now the only supported networking backend.

  - `slirp4netns` is no longer supported for rootless networking; `pasta` is now the default and only available option. Existing containers using `slirp4netns` must be migrated using `podman system migrate`.

  - Configuration was rewritten and now follows the [UAPI.6 Configuration Files Specification](https://uapi-group.org/specifications/specs/configuration_files_specification/).

    See https://github.com/podman-container-tools/podman/blob/v6.0.0/contrib/design-docs/config-file-parsing.md.

    Configuration files are now split into common, rootful and rootless versions. `virtualisation.containers` was updated to support the new configuration format.

    Configurations which set `graphroot` or `runroot` must move these from the common configuration to the rootful config because rootless podman reads this configuration now as well.

  - Upgrading with `nixos-rebuild boot` and rebooting is recommended, to complete the BoltDB migration and drop stale iptables rules.

  - See upstream release notes: https://github.com/podman-container-tools/podman/blob/v6.1.2/RELEASE_NOTES.md#600

- `virtualisation.podman.enable` now sets a default stable path for the init binary used by podman. This prevents containers using `--init` from breaking between updates. Containers started with `--init` must be recreated to pick up the new path.

- `qt.platformTheme` no longer supports the `gtk2` option as GTK 2 had reached end-of-life and will be removed in Nixpkgs.

- `pkgs.php` now points to PHP 8.5.

- `services.paperless` has been updated to paperless-ngx 3.0, a major release; review the [upstream v3 migration guide](https://docs.paperless-ngx.com/migration-v3/) before upgrading.

  - paperless-ngx 3 requires a non-default `PAPERLESS_SECRET_KEY`. The module now generates one automatically, reusing the key from earlier NixOS releases so existing sessions keep working; a key set via `environmentFile` still takes precedence.
  - The full-text search backend changed from Whoosh to Tantivy. The search index is rebuilt automatically on the first start after upgrading, which can take a while for large document sets.
  - Some settings changed or were removed (for example, an external database now needs an explicit `PAPERLESS_DBENGINE`); review your `services.paperless.settings` against the migration guide.

- `firefox` no longer defaults to allowing silent downgrades that can lead to loss of important browser state. This matches the behaviour which upstream Firefox has intended since version 67. In case of an intended or necessary downgrade, users are advised to use the [`-allow-downgrade` CLI argument](https://wiki.mozilla.org/Firefox/CommandLineOptions#-allow-downgrade) or `MOZ_ALLOW_DOWNGRADE=1` environment variable to accept the risk of data loss and continue using the profile. Users who frequently downgrade Firefox versions can use the `allowDowngrade` override to restore the previous behaviour of setting the environment variable by default.

- `services.alps` has been rewritten. See the [upstream repository](https://github.com/migadu/alps) for configuration.

- Nginx no longer includes the third-party `nginx-dav-ext-module` by default. The built-in HTTP DAV module is unchanged. If you use a directive from the extension, such as `dav_ext_methods`, add `services.nginx.additionalModules = [ pkgs.nginxModules.dav ];`.

- Support for the legacy U‐Boot image format has been removed from the initrd generators, as it is deprecated upstream and no longer used by any platform in Nixpkgs.

- `services.pid-fan-controller` no longer provides deep configuration rewriting and adheres now fully to RFC42.

- `strongSwan` has been updated to 6.1.0. The package is built without IKEv1 support.

- `hime` has been removed. Consider `fcitx5` with an input method module such as `fcitx5-array` or `fcitx5-anthy`.

- `wivrn` has dropped support for PulseAudio in 26.9. WiVRn now only supports audio through PipeWire.

- `programs.envision` has been removed because the `envision` package was unmaintained and thus dropped from nixpkgs.

- The `extraArgs` and `check` arguments to `nixos/lib/eval-config.nix` (and therefore to `lib.nixosSystem`) have been removed after being deprecated with a warning since 2021. Passing them is now an evaluation error. Instead of `extraArgs`, set `config._module.args`; instead of `check = false`, set `config._module.check = false`. The `extraArgs` attribute on the resulting configuration has been removed as well.

- Setting the newly added `xdg.directories.enable` to `true` (it is `false` by default) will cause `$XDG_CACHE_HOME`, `$XDG_CONFIG_HOME`, `$XDG_DATA_HOME`, and `$XDG_STATE_HOME` environment variables to be set to the values that should be used as a fallback if the variables are not set, as per [XDG Base Directory specification](https://specifications.freedesktop.org/basedir-spec/latest/). Theoretically, this should have no effect on compliant applications, but some applications only comply when they see those variables set, and otherwise just spam into the `$HOME` directory. This is wrong, but, hopefully, those applications at least know to *not* ignore their old files/directories in `$HOME` if those already exist. Otherwise, some breakage is going to happen.

- Rustical migrates from `settings.http.host` and `settings.http.port` to `settings.http.bind` to support UNIX domain sockets as well as TCP sockets in one setting.

- The `jetty_11` package has been removed as it reached end of life. Use `jetty_12` instead.

- The postsrsd module now supports integrating with Postfix as a milter. The [`services.postsrsd.configurePostfix`](../../nixos-options/services/postsrsd.md#servicespostsrsdconfigurepostfix) option has become an enum to reflect the different integration options. Boolean values are deprecated and will be removed in NixOS 27.05. The previous default `true` is equivalent to `socketmap`.

- `zammad` has been updated to v7.2.2 to fix recent security issues. Because this version drops support for `elasticsearch` v7 and since v8 is not available in nixpkgs so far, running Zammad with Elasticsearch currently is not supported. See [#568263](https://github.com/NixOS/nixpkgs/pull/568263) for details.

- `drasl` 4.0.0 has restructured its configuration options for user registration. See the [release notes](https://github.com/unmojang/drasl/blob/master/doc/release-notes.md#drasl-400) and review your `services.drasl.settings`.

- The Mullvad VPN service now has a separate toggle to enable the Mullvad VPN graphical user interface. If you have previously used Mullvad on a desktop by setting `services.mullvad-vpn.package` to `pkgs.mullvad-vpn`, you should now **unset that option**, and enable `services.mullvad-vpn.gui.enable`. The VPN will not work if `services.mullvad-vpn.package` is set to `pkgs.mullvad-vpn`, as `pkgs.mullvad-vpn` no longer contains the Mullvad Daemon; please ensure that `services.mullvad-vpn.package` is set to `pkgs.mullvad`, regardless if you plan to enable the graphical user interface or not.

- The [`parsedmarc`](../../nixos-manual/modules/services/monitoring/parsedmarc.md) module has switched its default search engine from Elasticsearch to OpenSearch. The `services.parsedmarc.provision.elasticsearch` option has been replaced by [`services.parsedmarc.provision.opensearch`](../../nixos-options/services/parsedmarc.md#servicesparsedmarcprovisionopensearch).

- TUI command of `tracexec` now allocates a pseudo terminal by default. Use `--no-tty` to run without one and redirect the tracee's stdin, stdout, and stderr to `/dev/null`. eBPF system-wide tracing continues to run without a pseudo terminal automatically. The old `-t/--tty` parameter is removed.

- A number of options for `services.llama-cpp` have been removed in favor of the structured [`services.llama-cpp.settings`](../../nixos-options/services/llama-cpp.md#servicesllama-cppsettings) option, attributes from which are used as arguments to `llama-server` executable, you can see all available options by running `llama-server --help`. Configuring model presets using Nix attribute set via `services.llama-cpp.modelsPreset` is no longer supported, please use `services.llama-cpp.settings.models-preset` with a path to an INI file containing desired options.

- `crowdsec` module has been rewritten. Some attributes have been moved and/or removed for better maintainability including bug fixes during startup.

- `postgresql_14` has been removed since it reached its end of life.

- `gitea` has been updated to major version 28.0.0. The full changelog can be found at <https://blog.gitea.com/release-of-28.0.0/> and the most important breaking changes are:

  - The `services.gitea.settings.server.DOMAIN` option has been removed upstream. `services.gitea.settings.server.ROOT_URL` must now be set.

  - Upstream disabled self-registration by default. To allow users to register by themselves, `services.gitea.settings.service.DISABLE_REGISTRATION = false` must be set.

  - Completed Actions runs are now deleted per default after 400 days. `services.gitea.settings.actions.RUN_RETENTION_DAYS` can be set to customize this.

- Scripted stage 1 has been removed. See the [26.05 release notes](../rl-2605.md#highlights) for details.

- `ensure-printers.service` has been replaced with an `ExecStartPost` hook in `cups.service`. If you have made any manual modifications to this unit, you should move the modifications to `cups.service` instead.

- `services.adguardhome` no longer supports `settings.schema_version` values below 23.

- The `NIX_XDG_DESKTOP_PORTAL_DIR` environment variable is no longer used in the `xdg-desktop-portal` package and is therefore no longer set in `xdg.portal` module. Instead the `XDG_DATA_DIRS` environment variable is used to find xdg-portals.

  If you were relying on `NIX_XDG_DESKTOP_PORTAL_DIR` to point at custom portal definitions, add the package providing them to `xdg.portal.extraPortals`.

- Python 2 has been removed from the top-level package set, as it is long past end-of-life. The `python2`, `python27`, `python2Full`, `python27Full`, `python2Packages`, and `python27Packages` attributes, along with the legacy `python`, `pythonFull`, and `pythonPackages` aliases, now throw an error directing you to `python3`. The `isPy2` and `isPy27` package flags have been removed accordingly. The only remaining Python 2 interpreter is vendored inside the `resholve` package for its `oil` dependency and is not exposed for general use.

- `services.bazarr` gained an RFC42-style [`services.bazarr.settings`](../../nixos-options/services/bazarr.md#servicesbazarrsettings) option backed by `DYNACONF_*` environment variables, with `_secret`-marker support for credentials via systemd's `LoadCredential=`. `services.bazarr.listenPort` is now `services.bazarr.settings.general.port`; existing configurations continue working via `mkRenamedOptionModule`. [`services.bazarr.settings.analytics.enabled`](../../nixos-options/services/bazarr.md#servicesbazarrsettingsanalyticsenabled) defaults to `false` on NixOS to opt users out of upstream's enabled-by-default telemetry.

- The [bazarr](../../nixos-options/services/bazarr.md#servicesbazarrenable) systemd service has been security hardened. If you are storing/accessing data in `/home`, you will need to adjust the `ProtectHome` option.

- For security reasons, wrapped programs in `security.wrappers` are now required to be ELF executables.

- `security.polkit.enablePkexecWrapper` has been introduced, making the `pkexec` setuid wrapper opt-in.

- `services.pghero` has been removed because the `pghero` package was unmaintained and thus dropped from Nixpkgs.

- `services.podgrab` has been removed because the `podgrab` package was unmaintained and thus dropped from Nixpkgs.

- `services.dspam` has been removed because the `dspam` package was unmaintained and thus dropped from Nixpkgs.

- Apache Kafka has dropped support for ZooKeeper mode. The `apacheKafka_3_9` and `apacheKafka_4_0` packages have been removed, as every remaining packaged version is KRaft-only. The `services.apache-kafka.zookeeper` option (previously an alias for `services.apache-kafka.settings."zookeeper.connect"`) has been removed; migrate your cluster to [KRaft](../../nixos-manual/modules/services/misc/kafka.md#kraft) mode instead.

- `virtualisation.containers.registries.block` / `insecure` / `search` were deprecated, because they mapped to the deprecated V1 `registries.conf` format. See the new option `virtualisation.containers.registries.settings` and [containers-registries.conf(5)](https://github.com/containers/image/blob/main/docs/containers-registries.conf.5.md) to migrate to the new configuration format.

- When Avahi's mDNS resolver is enabled (`services.avahi.nssmdns4` or `services.avahi.nssmdns6`), only the minimal mDNS resolver is enabled by default to avoid adding a 5 second delay to every failed reverse hostname lookup (e.g., delaying ping by 5 seconds). The "full" mDNS resolver now remains disabled unless `services.avahi.nssmdnsFull` is also enabled. Users who have customized [`/etc/mdns.allow`](https://github.com/avahi/nss-mdns/tree/master#etcmdnsallow) to allow mDNS domains not ending `.local` must enable `services.avahi.nssmdnsFull` to continue to resolve such domains.

- String values passed to `services.phpfpm.settings`, `services.phpfpm.pools.<name>.phpEnv`, and `services.phpfpm.pools.<name>.settings` are now properly quoted and escaped, except for the `${}` syntax that is left as-is. If you are manually escaping these values, please adjust accordingly.

- GitLab has been updated from 18.x to 19.x and requires PostgreSQL >= 17, as stated in the [documentation](https://docs.gitlab.com/19.1/install/requirements/#postgresql). Check the [upgrade guide](../../nixos-manual/modules/services/databases/postgresql.md#upgrading) in the NixOS manual on how to upgrade your PostgreSQL installation.

- `services.gitlab.registry` has been modified so that the GitLab container registry runs in the `gitlab-container-registry` system user. This behavior can be modified with the `services.gitlab.registry.user` option.

- `fail2ban` has been updated to 1.1.1, which has a few breaking changes compared to 1.1.0 ([changelog](https://github.com/fail2ban/fail2ban/blob/1.1.1/ChangeLog)).

- `openbao` has been updated to 2.7.0, which no longer includes the `pkcs11`, `alicloudkms`, `awskms`, `azurekeyvault`, `gcpckms` and `ocikms` seals, the LDAP, Kerberos and RADIUS auth methods, or the LDAP secrets engine. The seals are available as plugins in `pkgs.openbaoPlugins` and can be installed with [`services.openbao.plugins`](../../nixos-options/services/openbao.md#servicesopenbaoplugins). The `withHsm` override argument has been removed.

- `services.neo4j.tls.<policy_name>`: This policy is no longer enabled by default. If you rely on this policy, you must now explicitly opt-in by setting `services.neo4j.tls.<policy_name>.enable = true;`.

- `systemd.user.extraConfig` has been removed in favor of the structured [`systemd.user.settings.Manager`](../../nixos-options/systemd/user.md#systemdusersettingsmanager) option. Use `systemd.user.settings.Manager` to set any `systemd-user.conf(5)` option directly. For example, replace `systemd.user.extraConfig = "DefaultTimeoutStartSec=60";` with `systemd.user.settings.Manager.DefaultTimeoutStartSec = 60;`.

- `systemd.nspawn.<name>.settings` has been introduced to replace the individual `execConfig`, `filesConfig` and `networkConfig` options. A rename notice has been added so that existing configurations continue to work.

- `matrix-appservice-discord` was removed from nixpkgs along with its NixOS module (`services.matrix-appservice-discord`) as it is no longer actively maintained upstream. Use the actively-maintained puppeting bridge [`mautrix-discord`](../../nixos-options/services/mautrix-discord.md#servicesmautrix-discordenable) instead.

- `services.logrotate.configFile` has been removed. If you still need to load a config from another directory, use `include` directives within `services.logrotate.settings`.

- Home Assistant 2026.8.0 migrated its HTTP configuration from YAML into the frontend. After upgrading, any options configured under `services.home-assistant.config.http` can be removed. HTTP settings can now be configured from the Home Assistant frontend under [Settings → System → Network](https://my.home-assistant.io/redirect/network). If no HTTP settings were previously configured, Home Assistant will default to listening on all interfaces on port 8123.

- `services.timesyncd.extraConfig` has been removed in favor of the structured [`services.timesyncd.settings.Time`](../../nixos-options/services/timesyncd.md#servicestimesyncdsettingstime) option. Use `services.timesyncd.settings.Time` to set any `timesyncd.conf(5)` option directly. For example, replace `services.timesyncd.extraConfig = "PollIntervalMaxSec=180";` with `services.timesyncd.settings.Time.PollIntervalMaxSec = 180;`.

- `services.firezone.server.provision` has been removed because it was unmaintainable. Remove all uses of provisioning and use the Web UI to configure Firezone.

- `security.unprivilegedUsernsClone` has been removed. The option controls a sysctl only provided by the removed -hardened kernels. The removal should only affect users running custom hardened kernels. Disabling user-namespace is possible by setting `boot.kernel.sysctl."user.max_user_namespaces"` to zero, but not generally advised, as browsers, like firefox and chrome, and many other user tools use namespaces for sandboxing.

- The `services.syncthing` module now updates the Syncthing REST API using partial updates (`PATCH`) instead of full replacements (`PUT`) for general settings. Updating these settings was broken and prone to errors after updates, see [#428808](https://github.com/NixOS/nixpkgs/issues/428808) and [#528889](https://github.com/NixOS/nixpkgs/issues/528889). As a result, settings modified manually through the Syncthing Web UI that are not explicitly defined in your Nix configuration will now persist across rebuilds.

- `services.plantuml-server.packages.jetty` now supports `jetty_12`; it no longer supports `jetty_11`.

- `services.mtprotoproxy.extraConfig`, `services.mtprotoproxy.adTag`, `services.mtprotoproxy.users` and `services.mtprotoproxy.port` have been removed in favor of [`services.mtprotoproxy.settings`](../../nixos-options/services/mtprotoproxy.md#servicesmtprotoproxysettings).

- `services.sickbeard` has been removed because all remaining compatible forks were removed from Nixpkgs due to security concerns. See [#560697](https://github.com/NixOS/nixpkgs/issues/560697) for details.

- `services.nginx` has a new option to set the number of worker processes to launch. It's set by default to `auto` instead of the previous default `1`. Make sure to remove `worker_processes` from your own config (e.g. `services.nginx.appendConfig`) as nginx doesn't allow more than one definition.

- `services.komodo-periphery` has been updated to support version 2.0.0. Some options have been renamed to match the new configuration structure; compatibility aliases are provided for the renamed options. The `passkeys` and `outbound.onboardingKey` options have been removed; use `passkeyFiles`, `auth.privateKey`/`auth.corePublicKeys`, or `outbound.onboardingKeyFile` instead. New outbound mode configuration is available under `outbound.*`.

- `services.pdfding` has been updated to support pdfding version 1.14.0. The automated backup functionality `services.pdfding.backup` option has been removed.

- `sing-box` has been updated to 1.14.0, which has removed some deprecated options. See [upstream documentation](https://sing-box.sagernet.org/migration/) for details and migration options.

- `services.multipath.enable` no longer has any stage 1 implementation due to the removal of scripted stage 1.

- `services.pfix-srsd` and the supporting `pfixtools` package have been removed, as the project is dormant and does not support pcre2. `services.postsrsd` is the recommended replacement for Sender Rewriting Scheme support with Postfix.

- `services.quake3-server.port` has been removed in favor of the structured [`services.quake3-server.settings.net_port`](../../nixos-options/services/quake3-server.md#servicesquake3-serversettingsnet_port) option. Use `services.quake3-server.settings.net_port` to set any custom UDP port directly.

- `services.keycloak` now connects to the database created by [`services.keycloak.database.createLocally`](../../nixos-options/services/keycloak.md#serviceskeycloakdatabasecreatelocally), which is enabled by default, over the Unix socket with socket authentication. [`services.keycloak.database.passwordFile`](../../nixos-options/services/keycloak.md#serviceskeycloakdatabasepasswordfile) is no longer needed for it, and existing MySQL and MariaDB users are switched to socket authentication automatically. `createLocally` was previously silently ignored when `host` was changed, as were `name` and `username`; it now requires [`services.keycloak.database.host`](../../nixos-options/services/keycloak.md#serviceskeycloakdatabasehost) to be a socket path and [`services.keycloak.database.name`](../../nixos-options/services/keycloak.md#serviceskeycloakdatabasename) and [`services.keycloak.database.username`](../../nixos-options/services/keycloak.md#serviceskeycloakdatabaseusername) to be `keycloak`. External or self-provisioned databases require `services.keycloak.database.createLocally = false`.

- Package `overseerr` has been removed as the `overseerr` and `jellyseerr` projects were merged under `seerr`.

- The papra NixOS module is now hardening the systemd unit by default. If this breaks any of the configured directories, please reconfigure them through `services.papra.environment` to enable sandbox passthrough.

- The `image/repart.nix` module now requires users to explicitly enable its use via `image.repart.enable`.

- `dhcpcd` has been updated to 10.5, which hardens its control socket ([CVE-2026-56117](https://nvd.nist.gov/vuln/detail/CVE-2026-56117)). The world-accessible `/run/dhcpcd/unpriv.sock` is gone and `/run/dhcpcd/sock` is only accessible to the `dhcpcd` user, so unprivileged users can no longer query dhcpcd (e.g. `dhcpcd -U`, `dhcpcd --dumplease`). To grant a group read access, set [`networking.dhcpcd.readGroup`](../../nixos-options/networking/dhcpcd.md#networkingdhcpcdreadgroup). [`programs.captive-browser.enable`](../../nixos-options/programs/captive-browser.md#programscaptive-browserenable) sets it to `dhcpcd-read` when [`programs.captive-browser.dhcp-dns`](../../nixos-options/programs/captive-browser.md#programscaptive-browserdhcp-dns) is the default dhcpcd command, so add the users who run `captive-browser` to that group. `readGroup` only grants read access. Control commands, such as renewing or releasing a lease, still need root or a `controlgroup` (see `dhcpcd.conf(5)`).

- `services.selfoss.extraConfig` and `services.selfoss.database` have been removed in favor of the structured [`services.selfoss.settings`](../../nixos-options/services/selfoss.md#servicesselfosssettings) option. When moving the `database` options to `settings`, you should also switch to the upstream naming:

  - `type` → [`db_type`](../../nixos-options/services/selfoss.md#servicesselfosssettingsdb_type)
  - `host` → [`db_host`](../../nixos-options/services/selfoss.md#servicesselfosssettingsdb_host)
  - `name` → [`db_database`](../../nixos-options/services/selfoss.md#servicesselfosssettingsdb_database)
  - `username` → [`db_user`](../../nixos-options/services/selfoss.md#servicesselfosssettingsdb_user)
  - `password` → [`db_password`](../../nixos-options/services/selfoss.md#servicesselfosssettingsdb_password)
  - `port` → [`db_port`](../../nixos-options/services/selfoss.md#servicesselfosssettingsdb_port)

- `slskd` has been updated to v0.25.0, which renames the `global` option to `transfers`. Please review the [changelog](https://github.com/slskd/slskd/releases#release-0.25.0).

- `boot.iscsi-initiator` no longer has any stage 1 implementation due to the removal of scripted stage 1.

- [firefox-syncserver.database.type](../../nixos-options/services/firefox-syncserver.md#servicesfirefox-syncserverdatabasetype) no longer defaults to `"mysql"`. You must now explicitly choose between `"mysql"` and `"postgresql"`. New deployments should prefer PostgreSQL.

- `chatgpt` has been retargeted to OpenAI's new ChatGPT desktop app, while the previous app has been renamed to `chatgpt-classic`.

- NetBox was updated to `>= 4.7.0`. Have a look at the breaking changes of the [4.6 release](https://github.com/netbox-community/netbox/releases/tag/v4.6.0) and the [4.7 release](https://github.com/netbox-community/netbox/releases/tag/v4.7.0), and make the required changes to your configuration and database, if needed, before you upgrade to NixOS 26.11.

- `services.minio` has been removed because the `minio` package was abandoned upstream and therefore dropped from nixpkgs.

- The `services.scx` module has been removed. Please migrate to [`services.scx-loader`](../../nixos-options/services/scx-loader.md#servicesscx-loaderenable) instead.

- `hydra` has been updated to the Rust queue runner/evaluator:

  - `services.hydra.dbi` was replaced by [services.hydra.dbUrl](../../nixos-options/services/hydra.md#serviceshydradburl), which takes a `postgres://` URL instead of a DBI string.
  - `services.hydra.buildMachinesFiles` was removed. The queue runner no longer connects to build machines over SSH. Instead each build machine (including the Hydra host itself, if it should build) must enable [services.hydra-builder](../../nixos-options/services/hydra-builder.md#serviceshydra-builderenable) and point it at [services.hydra.queueRunner.grpc](../../nixos-options/services/hydra.md#serviceshydraqueuerunnergrpcport).
  - The queue runner, evaluator and the new `hydra-ws` log streaming service are configured via `services.hydra.queueRunner.settings`, [services.hydra.evaluatorSettings](../../nixos-options/services/hydra.md#serviceshydraevaluatorsettings) and `services.hydra.ws.settings` respectively, instead of `hydra.conf`.
  - The experimental `hydra-ad-hoc` service, which presents Hydra as a Nix daemon so that clients can submit builds directly, can be enabled with [services.hydra.adHoc.enable](../../nixos-options/services/hydra.md#serviceshydraadhocenable).
  - The queue runner, the builder and `hydra-ad-hoc` can export OpenTelemetry traces, see [services.hydra.queueRunner.otel.enable](../../nixos-options/services/hydra.md#serviceshydraqueuerunnerotelenable), [services.hydra-builder.otel.enable](../../nixos-options/services/hydra-builder.md#serviceshydra-builderotelenable) and [services.hydra.adHoc.otel.enable](../../nixos-options/services/hydra.md#serviceshydraadhocotelenable).
  - Jobsets are now evaluated by the Rust evaluator itself. `evaluator_workers`, `evaluator_max_memory_size`, `allow_import_from_derivation` and `eval_substituter` must be moved from `hydra.conf` to [services.hydra.evaluatorSettings](../../nixos-options/services/hydra.md#serviceshydraevaluatorsettings).
  - Hydra no longer looks up the programs it runs on `PATH`. Commands run by the `RunCommand` plugin and external plugins only find the packages listed in [services.hydra.pluginPath](../../nixos-options/services/hydra.md#serviceshydrapluginpath) on their `PATH`.
  - [services.hydra.tracker](../../nixos-options/services/hydra.md#serviceshydratracker) is now written to `hydra.conf`. It previously had no effect, since Hydra stopped reading `HYDRA_TRACKER` in 2022.

- The COSMIC desktop module now enables by default `system76-power` and `system76-scheduler` following upstream recommended packages. The previous power management service can be re-enabled by setting `services.power-profiles-daemon.enable = true`.

- Dank Linux has been renamed to [Dux Labs](https://duxlabs.dev) and the suite packages have been updated to `v2.0.0`.

  - The suite packages have been renamed: `dms-shell` to `dux-shell`, `dms-greeter` to `dux-greeter`, `dankcalendar` to `dux-calendar`, `dsearch` to `dux-search`, and `dgop` to `dux-gop`.
  - The NixOS options `programs.dms-shell`, `services.displayManager.dms-greeter`, and `programs.dsearch` have been renamed to `programs.dux-shell`, `services.displayManager.dux-greeter`, and `programs.dux-search`. The old package and option names remain available as deprecated aliases.
  - The `programs.dux-shell.enableVPN`, `enableDynamicTheming`, `enableAudioWavelength`, and `enableCalendarEvents` options have been removed. `matugen` and `cava` are now included in the default Dux Shell environment and can be excluded with `programs.dux-shell.excludePackages`. Networking and calendar backends are now configured separately.
  - `programs.dux-shell.enable` no longer enables `services.power-profiles-daemon` by default. Configure a power profile provider separately.

- `services.porn-vault.settings.persistence.libraryPath` needs to be appended with "/library" for existing users using a non-default value for that option, due to upstream changes.

- `services.porn-vault.settings` may need changes when using non-default options, due to upstream changes. Check the new default module config for reference.

- Flarum 2 is now available as `pkgs.flarum_2`. Flarum 1 has moved to `pkgs.flarum_1`, and `pkgs.flarum` is now a deprecated alias for it. [`services.flarum.package`](../../nixos-options/services/flarum.md#servicesflarumpackage) now defaults to:

  - `pkgs.flarum_1` if [`system.stateVersion`](../../nixos-options/system.md#systemstateversion) is older than 26.11, so existing installations keep running Flarum 1;
  - `pkgs.flarum_2` otherwise.

  Switching an existing installation to `pkgs.flarum_2` upgrades its database in place, which can't be undone. Back up the database first, and make sure every installed extension has a release for Flarum 2.

- `services.haste-server` has been removed because the `haste-server` package was dropped from Nixpkgs because the upstream was deleted.

- The Dawarich web service now uses systemd socket activation. With [`services.dawarich.configureNginx`](../../nixos-options/services/dawarich.md#servicesdawarichconfigurenginx) enabled (the default), it listens on the Unix socket [`services.dawarich.unixSocket`](../../nixos-options/services/dawarich.md#servicesdawarichunixsocket) and no longer on TCP port 3000. Set [`services.dawarich.webPort`](../../nixos-options/services/dawarich.md#servicesdawarichwebport) to keep listening on the TCP port as well.
