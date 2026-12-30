---
title: "Release 26.11 (\"Zokor\", 2026.12/03): Other Notable Changes"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-26.11-notable-changes"
license: "MIT"
part_of: "rl-2611.md"
---

# Release 26.11 ("Zokor", 2026.12/03): Other Notable Changes

- `shellhub-agent` was updated to 0.32.0. The agent now refuses a plain `http://` value for [`services.shellhub-agent.server`](../../nixos-options/services/shellhub-agent.md#servicesshellhub-agentserver) on a host that is not loopback. To keep a plain HTTP server, set `systemd.services.shellhub-agent.environment.SHELLHUB_ALLOW_INSECURE_SERVER = "true"`. SFTP for accounts with a restricted shell (for example `nologin` or `git-shell`) now needs `SHELLHUB_SFTP_ALLOW_RESTRICTED_SHELLS = "true"` in the same place.

- [services.immich-public-proxy](../../nixos-options/services/immich-public-proxy.md#servicesimmich-public-proxyenable) can now run the optional upload service, which lets visitors of a shared link send photos and videos into it, with [services.immich-public-proxy.upload.enable](../../nixos-options/services/immich-public-proxy.md#servicesimmich-public-proxyuploadenable).

- `services.k3s` and `services.rke2` now expose the images declared in `images` through a `/nix/store` directory symlinked into `/var/lib/rancher/${name}/agent/images/nixos/`. The directory's store path changes whenever any image derivation changes, which makes k3s/rke2 detect and re-import the new archives, while `/var/lib/rancher/${name}/agent/images/` itself remains a normal directory that can still be used for manually added images. Previously, each image was linked with a fixed file name directly in that directory, so the cluster would not notice image updates and old symlinks could become dangling. After upgrading, you may want to remove those dangling symlinks (that was the case already when you wanted to stop deploying an image).

- The `phpfpm` pool services are now more strongly hardened, most notably:

  - The number of capabilities the service needs was restricted to the ones phpfpm needs to start a pool. If your application does initialization in a `preStart`-hook of the `phpfpm`-service, this will likely break. Create a dedicated oneshot-unit with the correct permissions instead that starts before `phpfpm`.
  - UMask is 0007, i.e. files are by default no longer world-readable.
  - Allowed syscalls are restricted to [`@system-service`](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#id-1.15.2.1.2.8.2).
  - `phpfpm` still starts as root, so access to a lot of system-level resources is blocked now (e.g. clock, kernel modules, namespaces).

- `services.cassandra` now writes JVM crash logs (`hs_err_pid*.log`) to [`services.cassandra.homeDir`](../../nixos-options/services/cassandra.md#servicescassandrahomedir) instead of `/tmp`.

- `services.cassandra` now runs with `PrivateTmp`. Cassandra keeps no durable or high-traffic data in `/tmp`, so this change only improves the security posture, but at the cost of ease of access to some diagnostic files. The private `/tmp` is a directory on the same file system as before, and systemd removes it when the service stops. See [the section called “Diagnostics”](../../nixos-manual/modules/services/databases/cassandra.md#diagnostics) for the files that this affects, and for the commands that now need to run in the mount namespace of the service.

- `programs.regreet` has been renamed to `services.displayManager.regreet`.

- [`programs.hyprland`](../../nixos-options/programs/hyprland.md#programshyprlandenable) no longer installs a `cap_sys_nice` security wrapper for `Hyprland`. Since 0.57.0, Hyprland requests realtime scheduling from rtkit instead, so the module now enables [`security.rtkit`](../../nixos-options/security/rtkit.md#securityrtkitenable) by default.

- [`services.displayManager.regreet.theme.package`](../../nixos-options/services/displayManager.md#servicesdisplaymanagerregreetthemepackage) no longer defaults to `gnome-themes-extra`. GTK4 resolves the `Adwaita`, `Adwaita-dark` and `HighContrast` theme names itself, so regreet no longer installs those theme files system-wide. Add `environment.systemPackages = [ pkgs.gnome-themes-extra ];` if the rest of your environment relies on them.

- `services.keycloak` can now connect to MySQL and MariaDB over a Unix socket, like PostgreSQL, by setting [`services.keycloak.database.host`](../../nixos-options/services/keycloak.md#serviceskeycloakdatabasehost) to the socket file. The `junixsocket` plugins are now added automatically whenever `host` is a socket path, so manually added ones can be removed from [`services.keycloak.plugins`](../../nixos-options/services/keycloak.md#serviceskeycloakplugins).

- `services.harmonia` gained [`gc`](../../nixos-options/services/harmonia.md#servicesharmoniagcenable) options that run `harmonia-gc`, a faster reimplementation of `nix-collect-garbage`, either on demand via `harmonia-gc.service` or on a timer with `services.harmonia.gc.automatic` as an alternative to `nix.gc.automatic`.

- `services.nar-serve.domain` now applies. The option was declared, but the service never got it, thus it did nothing. With it set, nar-serve serves each store path under its own sub-domain.

- `services.pgbackrest` now keeps its lock files in `/run/pgbackrest` instead of `/tmp`, so that pgbackrest and the postgres user share access to them.

- `komodo` has been updated to the v2 release line (2.x). See the [upstream v1 → v2 upgrade guide](https://github.com/moghtech/komodo/releases/tag/v2.0.0).

- `services.kanidm` supports declarative entry management via [`services.kanidm.server.entryManagement.migrations`](../../nixos-options/services/kanidm.md#serviceskanidmserverentrymanagementmigrations) to import `person` and `group` records natively on server startup as a lightweight alternative to `services.kanidm.provision`.

- `temporal` has been updated to the 1.31 release line. Always consult the [upstream upgrade notes](https://docs.temporal.io/self-hosted-guide/upgrade-server) before upgrading between versions.

- The `tdarr-server`, `tdarr-node` and `tdarrPackages` package attributes have been replaced by `tdarr.server` and `tdarr.node`. The old names still work as deprecated aliases.

- The Xen Project Hypervisor has been [updated to version 4.22](https://wiki.xenproject.org/wiki/Xen_Project_4.22_Release_Notes), after [version 4.21](https://wiki.xenproject.org/wiki/Xen_Project_4.21_Release_Notes) was skipped in 26.05. The module now has a separate option to customise the OCaml-based Xen Store Daemon package, `virtualisation.xen.store.package`.

- The `shell_interact()` function on interactive runs of NixOS VM tests has been deprecated. Use the SSH backdoor instead.

- NixOS tests using `systemd-nspawn` containers now support graphical X11 applications, including keyboard input, screenshots, and OCR. The [interactive test driver](../../nixos-manual/development/running-nixos-tests-interactively.md#graphical-tests) opens each container's default X11 display in TigerVNC for observation and input.

- The `programs.fish.shellFunctions` option can now be used to create custom fish functions in a structured manner, as opposed to concatenating strings with `programs.fish.interactiveShellInit`.

**Example 27. Migrating fish functions to `programs.fish.shellFunctions`**

Custom fish functions have historically been defined like so:

```nix
{
  programs.fish.interactiveShellInit = ''
    function backup --argument filename --description "Creates a backup copy of a file in the current directory."
      cp $filename $filename.bak
    end
  '';
}
```

The above example can be migrated via the following structured code block:

```nix
{
  programs.fish.shellFunctions = {
    backup = {
      modifiers = {
        description = "Creates a backup copy of a file in the current directory.";
        argument = "filename";
      };
      body = ''
        cp $filename $filename.bak
      '';
    };
  };
}
```

- The new `programs.ssh.hosts` option can be used to add `Host` blocks to the client `ssh_config`, keyed by `Host` pattern, instead of writing them by hand via `programs.ssh.extraConfig`. Each block declares a `programs.ssh.hosts.<name>.order`, since `ssh_config` applies the first obtained value for each keyword.

- `services.openssh` now generates a hybrid post-quantum ML-DSA 44/Ed25519 host key at `/etc/ssh/ssh_host_mldsa44_ed25519_key` by default.

- `services.nebula` has been updated for version 1.12:

  - Nebula now creates runtime directories containing control and info sockets at `/var/run/nebula/<network>`.
  - The NixOS module enables both [`tun.use_offloads`](https://nebula.defined.net/docs/config/tun/#tunuse_offloads) and [`listen.udp_offloads`](https://nebula.defined.net/docs/config/listen/#listenudp_offloads) by default for increased performance.

- `services.esphome` has been rewritten to use the new [ESPHome Device Builder](https://github.com/esphome/device-builder) which replaces the previous ESPHome dashboard. Most settings have been converted to equivalent or comparable Device Builder settings. The option `services.esphome.usePing` has been removed since the Device Builder does not have such an option.

- `services.hostapd` gained [`interfaceName`](../../nixos-options/services/hostapd.md#serviceshostapdradiosnamenetworksnameinterfacename) per network, separating the interface name emitted in the hostapd configuration from the network attribute name. Secondary BSSs on different radios can now share an interface name (for example `mld0`) when configured as links of the same Wi-Fi 7 multi-link device with `settings.mld_ap = true`, which is required for MLO support. It defaults to the attribute name, so existing configurations are unchanged.

- NixOS VM tests now prefer to express durations and timeouts as `datetime.timedelta` values instead of bare numbers. Methods such as `machine.wait_until_succeeds`, `machine.sleep`, `retry`, and `polling_condition` now accept a `timedelta` (e.g., `machine.wait_for_unit("sshd.service", timeout=datetime.timedelta(minutes=1))`). Passing an `int`/`float` as seconds still works but now emits a deprecation warning. Argument names that explicitly defined units were preserved but have had `timedelta` equivalents introduced (`timeout_seconds` → `timeout`, `secs` → `duration`, `seconds_interval` → `interval`).

- `darwin.linux-builder-vz` has been added: a variant of `darwin.linux-builder` that runs the builder guest on Apple's Virtualization.framework via the new `vzvm` package, translating `x86_64-linux` builds with Rosetta instead of emulating them. Apple silicon hosts only. The guest boots on demand and powers off after 10 idle minutes, see `virtualisation.vz.idleTimeout`. As part of this, the `nixos/modules/profiles/nix-builder-vm.nix` profile has been split into the backend-neutral `nixos/modules/profiles/nix-builder.nix` and a QEMU-specific part. Existing imports of `nix-builder-vm.nix` keep working unchanged.

- `darwin.linux-builder` and `darwin.linux-builder-vz` now configure the guest Nix daemon to support NixOS tests using `systemd-nspawn` containers, including tests that share a network with QEMU VMs. The builders enable automatic UID allocation, the `auto-allocate-uids` and `cgroups` experimental features, and sandbox access to `/dev/net`. nix-darwin users must also add `"uid-range"` and `"devnet"` to `nix.linux-builder.supportedFeatures` so the host can schedule these tests on the builder.

- [services.netbox](../../nixos-options/services/netbox.md#servicesnetboxenable) has received a number of updates:

  - Default settings can now be introspected at [`services.netbox.settings`](../../nixos-options/services/netbox.md#servicesnetboxsettings).
  - Environment files can now be passed at [`services.netbox.environmentFiles`](../../nixos-options/services/netbox.md#servicesnetboxenvironmentfiles).
  - When Django [secret key](../../nixos-options/services/netbox.md#servicesnetboxsecretkeyfile) or [API token peppers](../../nixos-options/services/netbox.md#servicesnetboxapitokenpepperfiles) remain unset, random values will automatically be generated and stored below `/var/lib/netbox`.
  - Multiple peppers can now be maintained, which allows for pepper rotation.
  - All options to bind the gunicorn socket have been unified in [`services.netbox.bind`](../../nixos-options/services/netbox.md#servicesnetboxbind) and the default changed to a UNIX domain socket.
  - A cookie-cutter nginx vhost can be enabled at [`services.netbox.nginx.enable`](../../nixos-options/services/netbox.md#servicesnetboxnginxenable).

- The [monero](../../nixos-options/services/monero.md#servicesmoneroenable) systemd service has been security hardened.

- `security.run0.enableSudoAlias` now uses the `run0-sudo-shim` instead of a shell-script to improve compatibility.

- With `system.etc.overlay.mutable = false`, NixOS now ships an empty `/etc/machine-id` in the image. Previously the file was absent and systemd logged `System cannot boot: Missing /etc/machine-id and /etc/ is read-only` while `ConditionFirstBoot` fired on every boot. With this change, systemd now overlays a transient ID from `/run/machine-id` for the session, and `systemd-machine-id-commit.service` has `ConditionFirstBoot` so it writes the machine-id through to a persistent backing file when one is bind-mounted over `/etc/machine-id`. To persist the machine-id across reboots, bind-mount a writable file containing `uninitialized` over `/etc/machine-id` from the initrd, or set `systemd.machine_id=` on the kernel command line (use `systemd.machine_id=firmware` to derive a stable ID on hardware that supports it).

- `security.run0.persistentAuth` options have been added to support persistent session authentication. The timeout is configurable via `security.polkit.settings.Polkitd.ExpirationSeconds`.

- `services.phpfpm.pools.<name>.phpOptions`, `services.phpfpm.phpOptions` and `services.httpd.phpOptions` are now attribute sets instead of strings. Supplying the PHP configuration as strings is still supported for this release but prints a deprecation warning and will be removed in a future release. Please migrate, e.g. `services.phpfpm.pools.<name>.phpOptions = { "date.timezone" = "CET"; };`.

- [`virtualisation.qemu.firmware.enable`](../../nixos-options/virtualisation/qemu.md#virtualisationqemufirmwareenable) has been added to install QEMU firmware descriptors to `/etc/qemu/firmware`, making the corresponding firmware images discoverable by tools such as `systemd-vmspawn`. By default this exposes the firmware bundled with QEMU. Further firmware can be added via [`virtualisation.qemu.firmware.packages`](../../nixos-options/virtualisation/qemu.md#virtualisationqemufirmwarepackages), for example the new `OVMF-amdsev` and `OVMF-inteltdx` packages, which provide UEFI firmware for AMD SEV-SNP and Intel TDX confidential VMs.

- `boot.loader.systemd-boot` gained support for [Automatic Boot Assessment](https://systemd.io/AUTOMATIC_BOOT_ASSESSMENT/) via the new [`boot.loader.systemd-boot.bootCounting`](../../nixos-options/boot/loader.md#bootloadersystemd-bootbootcountingenable) options, allowing automatic detection of and recovery from bad NixOS generations. As part of this change, boot loader entries on the ESP/XBOOTLDR partition are now named `nixos-<content-hash>.conf` instead of `nixos-generation-<n>.conf`; existing entries are migrated automatically on the next `nixos-rebuild boot`/`switch`.

- The WordPress module now supports automatic database migrations using wp-cli after every package version update.

- PHP 8.2 (`pkgs.php82`) has been removed since it has reached its end of life.

- `services.nginx` gained a [`lua`](../../nixos-options/services/nginx.md#servicesnginxluaenable) option to enable Lua scripting via OpenResty's lua-nginx-module on a stock nginx, configuring `lua_package_path`/`lua_package_cpath` from the packages listed in [`services.nginx.lua.extraPackages`](../../nixos-options/services/nginx.md#servicesnginxluaextrapackages). Use this to add Lua to a regular nginx; for the full OpenResty platform (libraries that rely on its bundled lualib, such as `lua-resty-openidc`), set `services.nginx.package` to `pkgs.openresty` instead — the option configures the Lua search path for it too.

- `services.nginx.virtualHosts.<name>.locations.<name>` gained a new `useGrpcErrorPages` option. If enabled, it sets up error pages that are valid gRPC messages. This is useful if you proxy gRPC and want to emit errors from nginx, for example when adding authentication on top.

- `security.polkit.settings` was added for RFC 42-style configuration of the polkitd daemon.

- `security.polkit` now opens the `polkit-agent-helper@` sandbox for U2F and Yubico devices when `security.pam.services.polkit-1.u2f.enable` or `security.pam.services.polkit-1.yubicoAuth` is set. It previously followed the global `security.pam.u2f.enable` and `security.pam.yubico.enable`. The per-service options default to the global ones, so only configurations that disable them for `polkit-1` see a change.

- `boot.supportedFilesystems.ntfs` installs `ntfsprogs-plus` instead of `ntfs3g` on kernel version 7.1 and later, unless `boot.supportedFilesystems.ntfs-3g` is explicitly enabled.

- `services.i2pd` has been refactored to take [RFC42](https://github.com/NixOS/rfcs/blob/master/rfcs/0042-config-option.md)-compliant `settings`. In order to migrate, you will need to move existing config under `settings` and rename them in accordance with the [upstream config format](https://docs.i2pd.website/en/latest/user-guide/configuration/#available-options). In addition, `inTunnels` and `outTunnels` need to be renamed to `serverTunnels` and `clientTunnels` respectively.

- The `programs.fuse` module, which provides the `fusermount3` executable and the `/etc/fuse.conf` config file, is now opt-in. The obligation to enable it has been shifted to its various consumers (e.g. gvfs, flatpak, appimage, sshfs). This can break fuse consumers at runtime, that don't explicitly declare that dependency with a module, e.g the mounting functionality in various backup tools (borg, restic, rclone, ...).

- The [Grav CMS](https://getgrav.org/) package `grav` is now deprecated and users are directed to `grav_2`. Migrating sites to Grav 2 is a [manual process](https://learn.getgrav.org/20/migration/manual-migration) with this package since the migration plugin cannot modify the Nix store. The [`services.grav.package`](../../nixos-options/services/grav.md#servicesgravpackage) option defaults to `pkgs.grav_2` if [`system.stateVersion`](../../nixos-options/system.md#systemstateversion) >=26.11.

- The implementation of [`services.btrfs.autoScrub`](../../nixos-options/services/btrfs.md#servicesbtrfsautoscrubenable) has been refactored to use systemd templates. As part of this change, mountpoints to be scrubbed are now automatically mounted (if not already mounted) when the unit is started.

- `services.plausible` can now again seed an initial admin user declaratively via [`services.plausible.adminUser.email`](../../nixos-options/services/plausible.md#servicesplausibleadminuseremail). This makes fully declarative deployments safer: Otherwise the user needed to either accept Plausible's unauthenticated "first launch" setup wizard, which lets anyone reaching the instance create the first admin account, or do more work (deploying with NixOS's default binding to `localhost` without exposing it publicly, going through the wizard, and then deploying Plausible exposed to the Internet). This option was previously removed with NixOS 25.05 due to an upstream Plausible change making declarative admin creation more difficult, but this change re-implements the admin creation directly.

- `services.gitlab.registry` now uses PostgreSQL as database storage for new installations and supports old installations that use the filesystem as metadata storage. It creates the required PostgreSQL database and user. Users can manually migrate their filesystem based metadata storage. See [GitLab Container Registry Migration to database metadata store](../../nixos-manual/modules/services/misc/gitlab.md#gitlab-container-registry-migration-to-database-metadata-store).

- `services.fail2ban` now supports systemd socket activation via `fail2ban.socket`. The socket is owned by a system group `fail2ban` with mode `0660` (previously owned by the `root` group and had mode `0600`).

- `services.prometheus.exporters.fail2ban` now runs as `DynamicUser` instead of the `fail2ban-exporter` user.

- Enabling [`services.userborn`](../../nixos-options/services/userborn.md#servicesuserbornenable) on a system that was previously managed by the default `update-users-groups.pl` script now imports the legacy state from `/var/lib/nixos/` on the first switch. Locked stub entries are added to `/etc/passwd` and `/etc/group` for every name recorded in `uid-map`/`gid-map` that no longer has a live entry, so a previously-used UID/GID cannot be reassigned to a different user. Subordinate id ranges recorded in `auto-subuid-map` are seeded into the subid files as well. If the import fails, userborn does not start and the user database is left untouched. Inspect `journalctl -u userborn-import-legacy.service`, fix or remove the legacy state, and switch again. The import can be skipped entirely with [`services.userborn.importLegacyState`](../../nixos-options/services/userborn.md#servicesuserbornimportlegacystate)` = false`.

- `services.xserver.desktopManager.phosh` has been renamed to [`services.desktopManager.phosh`](../../nixos-options/services/desktopManager.md#servicesdesktopmanagerphoshenable). The old option path continues to work via a compatibility alias.

- `services.nftables` now stores rules to be deleted on reload in the "nftables" `RuntimeDirectory`. `/var/lib/nftables` is no longer used and `StateDirectory` directive was removed from the unit.

- The `newuidmap` and `newgidmap` security wrappers are now installed with `cap_setuid`/`cap_setgid` file capabilities instead of the setuid-root bit, matching shadow's `--with-fcaps` install mode and other major distributions. Rootless containers (podman, docker-rootless, unprivileged user namespaces) are unaffected. The only behavioural change is that mapping host uid 0 via `/etc/subuid` (which NixOS never configures by default) additionally requires `cap_setfcap`; users who explicitly grant uid 0 in a subuid range can restore the previous behaviour with `security.wrappers.newuidmap.capabilities = lib.mkForce "cap_setuid,cap_setfcap+ep";`.

- Added `virtualisation.oci-containers.containers.<name>.tmpFs` to configure `tmpfs` mounts on OCI containers. Refer to the [Docker engine documentation](https://docs.docker.com/engine/storage/tmpfs/) for the full list of mount options.

- The `authelia` module now uses systemd's `LoadCredential` to load all files defined in `secrets`. As such, these files no longer need to be readable by the authelia user and group: they can for example be set to be only readable by the root user.

- `zoneminder` has been updated to 1.38.x release. See [upstream release note](https://github.com/ZoneMinder/zoneminder/releases/tag/1.38.0). While database migration should happen automatically, it's recommended that you make a backup of the database before upgrading your system.

- `programs.kdeconnect` gained an [`openFirewall`](../../nixos-options/programs/kdeconnect.md#programskdeconnectopenfirewall) option (defaults to `true`, preserving previous behavior), allowing the firewall ports (1714-1764) to be opened independently of installing the package.

- The latest available version of Nextcloud is v35 (available as `pkgs.nextcloud35`). The installation logic is as follows:

  - If [`services.nextcloud.package`](../../nixos-options/services/nextcloud.md#servicesnextcloudpackage) is specified explicitly, this package will be installed (**recommended**).
  - If `system.stateVersion` is 26.11 or later, `pkgs.nextcloud35` will be installed by default.
  - If `system.stateVersion` is at least 26.05 but older than 26.11, `pkgs.nextcloud33` will be installed by default.
  - `nextcloud32` is EOL and was thus removed.
  - Nextcloud prohibits skipping major versions. If you are running v32, upgrade to v33 by setting `services.nextcloud.package = pkgs.nextcloud33;`. To upgrade from v33 to v35, first set `services.nextcloud.package = pkgs.nextcloud34;` and let the background migrations finish. If you are running a version older than v32, complete the earlier upgrade steps on a NixOS release that still packages those versions. See the [Nextcloud upgrade guide](https://docs.nextcloud.com/server/35/admin_manual/maintenance/upgrade.html).

- `trilium-desktop` and `trilium-server` have been updated to 0.104.0. This release includes security hardening fixes that may break functionality. [See upstream release note for details](https://github.com/TriliumNext/Trilium/releases/tag/v0.104.0).

- `nix` now supports running in "daemonless" mode by setting `nix.daemon.enable = false`. Under this mode all store operations must go through the [local store type](https://nix.dev/manual/nix/latest/store/types/local-store), which typically requires root permissions.

- `nix` build logs older than a given age can now be automatically deleted by setting the [`nix.buildLogRetention`](../../nixos-options/nix.md#nixbuildlogretention) option to a systemd time span (as described by [systemd.time(7)](https://www.freedesktop.org/software/systemd/man/systemd.time.html)).

- [Hister](https://github.com/asciimoo/hister), a web history service offering blazing fast, content-based search across visited websites. Available as [services.hister](../../nixos-options/services/hister.md#serviceshisterenable).

- The default of [`networking.firewall.checkReversePath`](../../nixos-options/networking/firewall.md#networkingfirewallcheckreversepath) changed to `"loose"` to align with upstream systemd. If your environment requires strict reverse path filtering, you must now explicitly configure it with `networking.firewall.checkReversePath = "strict";`.

- `services.photoprism` installations that are upgrading to version `260919-28c46a116` or later are advised to [migrate their library](https://docs.photoprism.app/user-guide/ai/face-recognition/#upgrading-an-existing-library) to take advantage of the newer face detection and embedding models. This can be done by using the `photoprism-manage` script.

- `healthchecks` now natively supports `*_FILE` options for all secrets, and the prior package experienced breakage related to its manual handling of these secret files, so the manual process was removed and users will need to configure out-of-store secrets through conventional means (e.g. sops, agenix, etc.)
