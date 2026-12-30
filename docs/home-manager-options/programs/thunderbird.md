---
title: "programs.thunderbird"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/thunderbird.html"
license: "MIT"
options: 40
---

# programs.thunderbird

## `programs.thunderbird.enable`

Whether to enable Thunderbird.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.package`

The thunderbird package to use.

**Type:** `package`

**Default:**

```nix
pkgs.thunderbird
```

**Example:**

```nix
pkgs.thunderbird-esr
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.finalPackage`

Resulting Thunderbird package.

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.languagePacks`

Thunderbird language packs to install and activate through enterprise policies.

Available language codes can be found on the releases page: `https://releases.mozilla.org/pub/thunderbird/releases/${version}/linux-x86_64/xpi/`, replacing `${version}` with the version of Thunderbird you have. If the version string of your Thunderbird package differs from the upstream version, override the internal `release` option.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "en-GB"
  "de"
]
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.nativeMessagingHosts`

Additional packages containing native messaging hosts that should be made available to Thunderbird extensions.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.policies`

Thunderbird enterprise policies. See the [list of policies](https://thunderbird.github.io/policy-templates/).

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DisableTelemetry = true;
  ExtensionSettings = {
    "addoncompatibility@opto.one" = {
      install_url = "https://addons.thunderbird.net/thunderbird/downloads/latest/addon-compatibility-check/latest.xpi";
      installation_mode = "normal_installed";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles`

Attribute set of Thunderbird profiles.

**Type:** `attribute set of (submodule)`

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.accountsOrder`

Custom ordering of accounts and local folders in Thunderbird's folder pane. The accounts are specified by their name. For declarative accounts, it must be the name of their attribute in `config.accounts.email.accounts` (or `config.programs.thunderbird.profiles.<name>.feedAccounts` for feed accounts). The local folders name can be found in the `mail.accountmanager.accounts` Thunderbird preference, for example with Settings > Config Editor ("account1" by default). Enabled accounts and local folders that aren't listed here appear in an arbitrary order after the ordered accounts.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
''
  [
    "my-awesome-account"
    "private"
    "work"
    "rss"
    /* Other accounts in arbitrary order */
  ]
''
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.calendarAccountsOrder`

Custom ordering of calendar accounts. The accounts are specified by their name. For declarative accounts, it must be the name of their attribute in `config.accounts.calendar.accounts`. Enabled accounts that aren't listed here appear in an arbitrary order after the ordered accounts.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
''
  [
    "my-awesome-account"
    "private"
    "work"
    "holidays"
    /* Other accounts in arbitrary order */
  ]
''
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories`

Attribute set of LDAP directories.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "Work LDAP" = {
    baseDN = "ou=People,dc=company,dc=com";
    hostname = "ldap.company.com";
  };
}
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.baseDN`

The base distinguished name to search in. See [ldapsearch](https://docs.ldap.com/ldap-sdk/docs/tool-usages/ldapsearch.html).

**Type:** `string`

**Example:**

```nix
"ou=People,dc=example,dc=edu"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.bindDN`

The distinguished name of the user account for authentication. See [ldapsearch](https://docs.ldap.com/ldap-sdk/docs/tool-usages/ldapsearch.html).

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.hostname`

Hostname of the directory server.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.isDefault`

Whether LDAP directory server is the default. Only one default may be set.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.name`

User-friendly name of the directory server. Defaults to the name of the attribute set.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.port`

The port to connect to. Defaults to 389 if ssl is disabled, or 636 if ssl is enabled.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if config.ssl then 636 else 389
```

**Example:**

```nix
389
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.searchFilter`

Additional filters to apply to LDAP searches.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"(objectclass=person)"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.settings`

Attribute set of extra settings to add to this Thunderbird LDAP directory configuration. The `id` given as argument is an automatically generated directory identifier.

**Type:** `function that evaluates to a(n) attribute set of (boolean or signed integer or string)`

**Default:**

```nix
_: { }
```

**Example:**

```nix
id: {
  "ldap_2.servers.ldap_${id}.maxHits" = 1000;
  "ldap_2.servers.ldap_${id}.auth.saslmech" = "GSSAPI";
};
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.ssl`

Whether to use SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.directories.<name>.subtree`

Set to false to use only a single level directory.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.extensions`

List of ‹name› add-on packages to install for this profile.

Note that it is necessary to manually enable extensions inside ‹name› after the first installation.

To automatically enable extensions add `"extensions.autoDisableScopes" = 0;` to [`programs.thunderbird.profiles.<profile>.settings`](#programsthunderbirdprofilesnamesettings)

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.some-thunderbird-extension
]
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.extraConfig`

Extra preferences to add to `user.js`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.feedAccounts`

Attribute set of feed accounts. Feeds themselves have to be managed through Thunderbird's settings. This option allows feeds to coexist with declaratively managed email accounts.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.feedAccounts.<name>.name`

This feed account's name.

**Type:** `string` (read only)

**Default:**

```nix
"‹name›"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.isDefault`

Whether this is a default profile. There must be exactly one default profile.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.name`

This profile's name.

**Type:** `string` (read only)

**Default:**

```nix
"‹name›"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.search`

Declarative search engine configuration.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.search.default`

The default search engine used in the address bar and search bar.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"ddg"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.search.engines`

Attribute set of search engine configurations. Engines that only have `metaData` specified will be treated as builtin to Thunderbird.

See [SearchEngine.jsm](https://searchfox.org/mozilla-central/rev/e3f42ec9320748b2aab3d474d1e47075def9000c/toolkit/components/search/SearchEngine.sys.mjs#890-923) in Thunderbird's source for available options. We maintain a mapping to let you specify all options in the referenced link without underscores, but it may fall out of date with future options.

Note, `icon` is also a special option added by Home Manager to make it convenient to specify absolute icon paths.

**Type:** `attribute set of attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nix-packages = {
    name = "Nix Packages";
    urls = [{
      template = "https://search.nixos.org/packages";
      params = [
        { name = "type"; value = "packages"; }
        { name = "query"; value = "{searchTerms}"; }
      ];
    }];

    icon = "${pkgs.nixos-icons}/share/icons/hicolor/scalable/apps/nix-snowflake.svg";
    definedAliases = [ "@np" ];
  };

  nixos-wiki = {
    name = "NixOS Wiki";
    urls = [{ template = "https://wiki.nixos.org/w/index.php?search={searchTerms}"; }];
    iconMapObj."16" = "https://wiki.nixos.org/favicon.ico";
    definedAliases = [ "@nw" ];
  };

  bing.metaData.hidden = true;
  google.metaData.alias = "@g"; # builtin engines only support specifying one additional alias
}
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.search.force`

Whether to force replace the existing search configuration. This is recommended since Thunderbird will replace the symlink for the search configuration on every launch, but note that you'll lose any existing configuration by enabling this.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.search.meta.maintainers`

List of maintainers of each module. This option should be defined at most once per module.

The option value is not a list of maintainers, but an attribute set that maps module file names to lists of maintainers.

**Type:** `list of lib.maintainers`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ lib.maintainers.alice lib.maintainers.bob ]
```

**Declared in:** [nixpkgs/lib/modules/generic/meta-maintainers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/modules/generic/meta-maintainers.nix)

## `programs.thunderbird.profiles.<name>.search.meta.teams`

List of team maintainers of each module. This option should be defined at most once per module.

**Type:** `list of lib.teams`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ lib.teams.acme lib.teams.haskell ]
```

**Declared in:** [nixpkgs/lib/modules/generic/meta-maintainers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/modules/generic/meta-maintainers.nix)

## `programs.thunderbird.profiles.<name>.search.order`

The order the search engines are listed in. Any engines that aren't included in this list will be listed after these in an unspecified order.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "ddg"
  "google"
]
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.search.privateDefault`

The default search engine used in the Private Browsing.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"ddg"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.settings`

Preferences to add to this profile's `user.js`.

**Type:** `Thunderbird preference (int, bool, string, and also attrs, list, float as a JSON string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "mail.spellcheck.inline" = false;
  "mailnews.database.global.views.global.columns" = {
    selectCol = {
      ordinal = 1;
      visible = false;
    };
    threadCol = {
      ordinal = 2;
      visible = true;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.unifiedFolders.enable`

Whether to declare the hidden account that Thunderbird uses for the "Unified Folders" view of the folder pane.

Thunderbird makes this account when you first use the view, and adds it to `mail.accountmanager.accounts`. This module sets that preference, so the account is removed from the list at each start. Thunderbird then makes a new account, and the settings of the unified folders (for example, their columns) are lost. Enable this option if you use the view.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.userChrome`

Custom Thunderbird user chrome CSS.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  /* Hide tab bar in Thunderbird */
  #tabs-toolbar {
    visibility: collapse !important;
  }
''
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.userContent`

Custom Thunderbird user content CSS.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  /* Hide scrollbar on Thunderbird pages */
  *{scrollbar-width:none !important}
''
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.profiles.<name>.withExternalGnupg`

Allow Thunderbird to use external GnuPG secret keys through GPGME, as used by its documented smartcard and external-key workflow.

This installs `gpgme` and sets `mail.openpgp.allow_external_gnupg`. Public keys and key acceptance settings still live in Thunderbird's internal OpenPGP key manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `programs.thunderbird.settings`

Attribute set of Thunderbird preferences to be added to all profiles.

**Type:** `Thunderbird preference (int, bool, string, and also attrs, list, float as a JSON string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "general.useragent.override" = "";
  "privacy.donottrackheader.enabled" = true;
}
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)
