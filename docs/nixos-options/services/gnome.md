---
title: "services.gnome"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gnome"
license: "MIT"
options: 24
---

# services.gnome

## `services.gnome.at-spi2-core.enable`

Whether to enable at-spi2-core, a service for the Assistive Technologies available on the GNOME platform.

Enable this if you get the error or warning `The name org.a11y.Bus was not provided by any .service files`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/gnome/at-spi2-core.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/at-spi2-core.nix)

## `services.gnome.core-apps.enable`

Whether to enable GNOME core apps.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.gnome.core-developer-tools.enable`

Whether to enable GNOME core developer tools.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.gnome.core-os-services.enable`

Whether to enable essential services for GNOME3.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.gnome.core-shell.enable`

Whether to enable GNOME Shell services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.gnome.evolution-data-server.enable`

Whether to enable Evolution Data Server, a collection of services for storing addressbooks and calendars.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/evolution-data-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/evolution-data-server.nix)

## `services.gnome.evolution-data-server.plugins`

Plugins for Evolution Data Server.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/desktops/gnome/evolution-data-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/evolution-data-server.nix)

## `services.gnome.games.enable`

Whether to enable GNOME games.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktop-managers/gnome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktop-managers/gnome.nix)

## `services.gnome.gcr-ssh-agent.enable`

Whether to enable GCR SSH agent.

**Type:** `boolean`

**Default:**

```nix
config.services.gnome.gnome-keyring.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/gcr-ssh-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gcr-ssh-agent.nix)

## `services.gnome.gcr-ssh-agent.package`

The GCR package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gcr_4
```

**Declared in:** [nixos/modules/services/desktops/gnome/gcr-ssh-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gcr-ssh-agent.nix)

## `services.gnome.glib-networking.enable`

Whether to enable network extensions for GLib.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/glib-networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/glib-networking.nix)

## `services.gnome.gnome-browser-connector.enable`

Whether to enable native host connector for the GNOME Shell browser extension, a DBus service allowing to install GNOME Shell extensions from a web browser .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/gnome-browser-connector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gnome-browser-connector.nix)

## `services.gnome.gnome-initial-setup.enable`

Whether to enable GNOME Initial Setup, a Simple, easy, and safe way to prepare a new system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/gnome-initial-setup.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gnome-initial-setup.nix)

## `services.gnome.gnome-keyring.enable`

Whether to enable GNOME Keyring daemon, a service designed to take care of the user's security credentials, such as user names and passwords .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/gnome-keyring.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gnome-keyring.nix)

## `services.gnome.gnome-online-accounts.enable`

Whether to enable GNOME Online Accounts daemon, a service that provides a single sign-on framework for the GNOME desktop.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/gnome/gnome-online-accounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gnome-online-accounts.nix)

## `services.gnome.gnome-remote-desktop.enable`

Whether to enable Remote Desktop support using Pipewire.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/gnome-remote-desktop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gnome-remote-desktop.nix)

## `services.gnome.gnome-settings-daemon.enable`

Whether to enable GNOME Settings Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/gnome-settings-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gnome-settings-daemon.nix)

## `services.gnome.gnome-software.enable`

Whether to enable GNOME Software, package manager for GNOME.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/gnome-software.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gnome-software.nix)

## `services.gnome.gnome-user-share.enable`

Whether to enable GNOME User Share, a user-level file sharing service for GNOME.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/gnome-user-share.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/gnome-user-share.nix)

## `services.gnome.localsearch.enable`

Whether to enable LocalSearch, indexing services for TinySPARQL search engine and metadata storage system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/gnome/localsearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/localsearch.nix)

## `services.gnome.rygel.enable`

Whether to enable Rygel UPnP Mediaserver.

You will need to also allow UPnP connections in firewall, see the following [comment](https://github.com/NixOS/nixpkgs/pull/45045#issuecomment-416030795).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/gnome/rygel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/rygel.nix)

## `services.gnome.rygel.package`

The rygel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rygel
```

**Declared in:** [nixos/modules/services/desktops/gnome/rygel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/rygel.nix)

## `services.gnome.sushi.enable`

Whether to enable Sushi, a quick previewer for nautilus.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/gnome/sushi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/sushi.nix)

## `services.gnome.tinysparql.enable`

Whether to enable TinySPARQL services, a search engine, search tool and metadata storage system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/gnome/tinysparql.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/tinysparql.nix)
