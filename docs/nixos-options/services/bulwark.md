---
title: "services.bulwark"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bulwark"
license: "MIT"
options: 130
---

# services.bulwark

## `services.bulwark.enable`

Whether to enable Bulwark, a modern, self-hosted webmail client for Stalwart Mail Server..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.package`

The bulwark package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bulwark
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.admin`

Bulwark Admin configuration

**Type:** `null or (open submodule of (JSON value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.admin.passwordHashFile`

File containing the admin password hash

Generate with

```
SALT=$(openssl rand -hex 32)
HASH64=$(openssl kdf \
  -kdfopt pass:"YOUR-PASSWORD" \
  -kdfopt hexsalt:$SALT \
  -keylen 64 -kdfopt n:16384 -kdfopt r:8 -kdfopt p:1 \
  -binary SCRYPT | base64)
SALT64=$(echo $SALT | xxd -r -p | base64)

echo "\$scrypt\$N=16384,r=8,p=1\$$SALT64\$$HASH64"
```

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.admin.sessionTTL`

Admin session lifetime in seconds

**Type:** `signed integer`

**Default:**

```nix
3600
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.admin.trustedProxyDepth`

Number of `X-Forwarded-For` hops to trust when resolving the client IP for admin sessions and audit logs.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.admin_state_dir`

State dir - runtime mutations. Holds admin-state.json (login timestamps), audit.log, and the bootstrap setup token. Always read-write.

**Type:** `string`

**Default:**

```nix
"/var/lib/bulwark/admin-state"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.hostname`

Hostname the server binds to.

**Type:** `string`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.plugins`

Additional plugins to be used.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.bulwark-plugins; [
  {
    package = calendar-agenda;
  }
  {
    package = spam-score;
    forceEnabled = true;
  }
  {
    package = external-link-warning;
    config.trustedDomains = "example.com";
  }
] ++ [
  {
    package = mkBulwarkPlugin {
      name = "gravatar";
      version = "1.3.1";
      hash = "sha256-Rz+xgBw4mfQcdGvQnPLrrW5i4nDQYwMt5Y37gZ2WxyE=";
    };
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.plugins.*.package`

Plugin package

**Type:** `package`

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.plugins.*.config`

Plugin configuration

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.plugins.*.forceEnabled`

Whether this plugin is force-enabled (users cannot disable).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies`

Bulwark Policy configuration

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.approvedPlugins`

Approved Plugins

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.calendarTasksEnabled`

Show task panel in calendar view.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.contactsEnabled`

Enable contacts/address book features.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.crossAllViewEnabled`

Allow an All mail entry in the Unified Mailbox section that lists all mail across the account and its shared folders (or every account when the cross-account sub-option is on). Honors the user's folder selection. Requires the matching per-user toggle in Settings → Appearance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.crossStarredViewEnabled`

Allow a Starred entry in the Unified Mailbox section that lists flagged/starred mail across the account and its shared folders (or every account when the cross-account sub-option is on). Honors the user's folder selection. Requires the matching per-user toggle in Settings → Appearance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.crossUnreadViewEnabled`

Allow an Unread entry in the Unified Mailbox section that lists unread mail across the account and its shared folders (or every account when the cross-account sub-option is on). Honors the user's folder selection. Requires the matching per-user toggle in Settings → Appearance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.customKeywordsEnabled`

Allow user-created labels and tags.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.debugModeEnabled`

Allow users to enable debug/diagnostic mode.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.externalContentEnabled`

Allow users to choose external content loading policy.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.filesEnabled`

Enable file storage via WebDAV. WARNING: Large uploads can cause Stalwart/RocksDB instability. Not recommended for production.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.folderIconsEnabled`

Allow custom folder icon picker.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.hoverActionsConfigEnabled`

Allow users to customize email hover actions.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.pluginsEnabled`

Allow the plugin system to load and run plugins for users.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.requirePluginApproval`

User-uploaded plugins must be approved by an admin before they can be enabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.settingsExportEnabled`

Allow users to export and import settings JSON.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.sidebarAppsEnabled`

Allow custom web apps in navigation rail.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.smimeEnabled`

Enable certificate management and email signing.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.templatesEnabled`

Allow email template creation and library.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.themesEnabled`

Allow users to select and apply themes.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.features.unifiedCrossAccountEnabled`

Allow users to expand the Unified Mailbox beyond the active account boundary so its lists merge across every logged-in account. When off, the Unified Mailbox stays within the active account and its shared folders.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.forceEnabledPlugins`

Force-enabled Plugins

**Type:** `list of string`

**Default:**

```nix
map (plugin: plugin.package.pluginName) (
  filter (plugin: plugin.forceEnabled) config.services.bulwark.plugins
);
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.forceEnabledThemes`

Force-enabled Themes

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.pushRelayUrl`

Override the Web Push relay URL shown in user notification settings.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.pushRelayUrlLocked`

Whether the Web Push relay URL is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.animationsEnabled`

Appearance: Animations

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.animationsEnabled.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.animationsEnabled.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.autoSelectReplyIdentity`

Composer: Auto-select Reply Identity

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.autoSelectReplyIdentity.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.autoSelectReplyIdentity.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.calendarNotificationsEnabled`

Notifications: Calendar Notifications

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.calendarNotificationsEnabled.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.calendarNotificationsEnabled.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.debugMode`

Advanced: Debug Mode

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.debugMode.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.debugMode.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.defaultReplyMode`

Composer: Default Reply Mode

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.defaultReplyMode.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.defaultReplyMode.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.deleteAction`

Email: Delete Action

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.deleteAction.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.deleteAction.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.density`

Appearance: Density

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.density.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.density.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.emailNotificationsEnabled`

Notifications: Email Notifications

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.emailNotificationsEnabled.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.emailNotificationsEnabled.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.emailsPerPage`

Email: Emails Per Page

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.emailsPerPage.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.emailsPerPage.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.externalContentPolicy`

Email: External Content Policy

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.externalContentPolicy.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.externalContentPolicy.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.fontSize`

Appearance: Font Size

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.fontSize.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.fontSize.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.mailLayout`

Email: Mail Layout

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.mailLayout.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.mailLayout.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.markAsReadDelay`

Email: Mark as Read Delay

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.markAsReadDelay.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.markAsReadDelay.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.plainTextMode`

Composer: Plain Text Only

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.plainTextMode.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.plainTextMode.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.sendConfirmation`

Composer: Send Confirmation

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.sendConfirmation.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.sendConfirmation.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.sessionTimeout`

Privacy: Session Timeout

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.sessionTimeout.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.sessionTimeout.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.showPreview`

Email: Show Preview

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.showPreview.hidden`

Whether this option is hidden.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.restrictions.showPreview.locked`

Whether this option is locked.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.themePolicy.defaultThemeId`

Theme applied when users have not chosen one.

**Type:** `null or one of "builtin-flat-fields", "builtin-qui", "builtin-nord", "builtin-catppuccin", "builtin-solarized", "builtin-roundcube-elastic", "builtin-aurora-glass"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.themePolicy.disabledBuiltinThemes`

Disabled builtin Themes

**Type:** `list of (one of "builtin-flat-fields", "builtin-qui", "builtin-nord", "builtin-catppuccin", "builtin-solarized", "builtin-roundcube-elastic", "builtin-aurora-glass")`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.policies.themePolicy.disabledThemes`

Disabled Themes

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.port`

Port the server listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings`

Bulwark configuration. Check [the example env configuration](https://github.com/bulwarkmail/webmail/blob/1.8.1/.env.example) for more configuration options, keys are written in camel case.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.allowCustomJmapEndpoint`

Allow users to specify a custom JMAP server URL on the login form. When enabled, a "JMAP Server" field appears on the login page. Users can connect to any JMAP-compatible server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.autoSsoEnabled`

Automatically redirect to SSO provider on load.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.branding`

Branding configuration. Check [the example env configuration](https://github.com/bulwarkmail/webmail/blob/1.8.1/.env.example#L191), keys are written in camel case.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.branding.appName`

App name displayed in the UI, browser tab title, and PWA manifest.

**Type:** `string`

**Default:**

```nix
"Webmail"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.domainBranding`

When you serve the webmail on multiple hostnames, each hostname can override a subset of branding fields. Unset fields fall back to the global values. Match is on the request's Host (or X-Forwarded-Host) header.

Use "*." to match any subdomain (e.g. "*.example.com" matches mail.example.com and any deeper subdomain, but NOT example.com). Exact matches always win over wildcards; the longest wildcard suffix wins among multiple wildcard matches.

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.domainBranding.<name>.appName`

App name displayed in the UI, browser tab title, and PWA manifest.

**Type:** `string`

**Default:**

```nix
"Webmail"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.extensionDirectoryUrl`

URL of the BulwarkMail extension directory for the admin marketplace.

**Type:** `string`

**Default:**

```nix
"https://extensions.bulwarkmail.org"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.jmapServerAutoPickByDomain`

When users type their email, automatically select the matching server from `settings.jmapServers`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.jmapServerUrl`

URL of your JMAP-compatible mail server (required unless `settings.allowCustomJmapEndpoint` is set).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.jmapServers`

Allow users to connect to multiple JMAP servers.

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.jmapServers.<name>.domains`

Email domains

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.jmapServers.<name>.label`

Server label

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.jmapServers.<name>.url`

JMAP URL

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.logFormat`

Log format: `text` (colored, human-readable) or `json` (structured, for log aggregation)

**Type:** `one of "text", "json"`

**Default:**

```nix
"text"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.logLevel`

Log level: `error`, `warn`, `info`, or `debug`

**Type:** `one of "error", "warn", "info", "debug"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth`

OAuth / OpenID Connect. Options are prefixed with `oauth` and the `oauth` submodule is flattened, so `oauth.clientId` turns to `oauthClientId`.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.enabled`

Set to `true` to use OAuth instead of basic JMAP authentication.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.allowPrivateEndpoints`

Allow OAuth discovery to resolve to private (RFC-1918 / loopback) addresses. Off by default as an SSRF guard. Enable for split-DNS deployments where the OAuth issuer's public hostname resolves to an internal IP from this server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.authorizeUrl`

Overrides only the user-facing authorize endpoint (e.g. a per-brand login host). Discovery, token exchange and refresh keep using `settings.oauth.issuerUrl`. Leave unset to use the authorization_endpoint from discovery.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.clientId`

OAuth client ID registered with your identity provider.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.clientSecretFile`

Path to a file containing the OAuth client secret (server-side only, never exposed to the browser).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.extraScopes`

Additional OpenID Connect scopes (urn:ietf:params:oauth:...).

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.issuerUrl`

OpenID Connect issuer URL for discovery.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.only`

Set to `true` to only allow OAuth login (hides username/password form).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.oauth.scopes`

OpenID Connect scopes.

**Type:** `string`

**Default:**

```nix
"openid email profile"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.sessionSecretFile`

Path to a file containing the secret key for encrypting "Remember me" sessions and settings sync data. Required for both "Remember me" and settings sync features. Generate with: openssl rand -base64 32

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.settingsSyncEnabled`

Enable server-side settings persistence (requires `settings.sessionSecretFile`). When enabled, user settings are encrypted and stored on the server, allowing them to sync across browsers and devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.stalwartAdminAccess`

What a Stalwart admin account grants in the Bulwark admin dashboard.

auto - Stalwart admins see the admin shield and are signed into /admin without the Bulwark admin password. password - Stalwart admins see the shield, but must enter the Bulwark admin password. off - Stalwart admin status is ignored: no shield, and /admin is reachable only via /admin/login with the admin password.

**Type:** `one of "auto", "password", "off"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings.stalwartFeaturesEnabled`

Enable Stalwart-specific features (password change, sieve filters, etc.). Set to `false` to disable if using a non-Stalwart JMAP server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.settings_data_dir`

Directory for storing encrypted settings files.

**Type:** `string`

**Default:**

```nix
"/var/lib/bulwark/settings"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.telemetry`

Anonymous Telemetry

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.telemetry.enabled`

Anonymous instance telemetry is OPT-IN and disabled by default. Enabling it helps us understand how Bulwark is used so we can make the product better. Heartbeats contain no PII: version, platform, bucketed account counts, and feature toggles only - never email addresses, hostnames, or IPs. See https://bulwarkmail.org/docs/legal/privacy/telemetry for the full schema.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.telemetry.data_dir`

Directory for telemetry state: instance id, consent, login HMACs.

**Type:** `string`

**Default:**

```nix
"/var/lib/bulwark/telemetry"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.updateCheck`

The app periodically checks for new releases and shows a notice

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.updateCheck.enabled`

Whether to enable update checks

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.updateCheck.url`

Override the endpoint it checks. Takes priority over the on-disk state file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)

## `services.bulwark.version_check_data_dir`

Version check dir - necessary to perform version checks.

**Type:** `string`

**Default:**

```nix
"/var/lib/bulwark/version-check"
```

**Declared in:** [nixos/modules/services/web-apps/bulwark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bulwark.nix)
