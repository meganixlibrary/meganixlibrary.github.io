---
title: "services.kanidm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kanidm"
license: "MIT"
options: 59
---

# services.kanidm

## `services.kanidm.package`

The kanidm package to use. Must be set to an explicit version.

**Type:** `package`

**Default:**

```nix
pkgs.kanidm
```

**Example:**

```nix
kanidm_1_8
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.client.enable`

Whether to enable the Kanidm client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.client.settings`

Configure Kanidm clients, needed for the PAM daemon. See [the documentation](https://kanidm.github.io/kanidm/stable/client_tools.html#kanidm-configuration) and [example configuration](https://github.com/kanidm/kanidm/blob/master/examples/config) for possible values.

**Type:** `open submodule of (TOML value)`

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.client.settings.uri`

Address of the Kanidm server.

**Type:** `string`

**Example:**

```nix
"http://127.0.0.1:8080"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.enable`

Whether to enable provisioning of groups, users and oauth2 resource servers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.acceptInvalidCerts`

Whether to allow invalid certificates when provisioning the target instance. By default this is only allowed when the instanceUrl is localhost. This is dangerous when used with an external URL.

**Type:** `boolean`

**Default:**

```nix
"hasPrefix \"https://localhost:\" cfg.provision.instanceUrl"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.adminPasswordFile`

Path to a file containing the admin password for kanidm. Do NOT use a file from the nix store here!

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/kanidm-admin-password"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.autoRemove`

Determines whether deleting an entity in this provisioning config should automatically cause them to be removed from kanidm, too. This works because the provisioning tool tracks all entities it has ever created. If this is set to false, you need to explicitly specify `present = false` to delete an entity.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.extraJsonFile`

A JSON file for provisioning persons, groups & systems. Options set in this file take precedence over values set using the other options. The files get deeply merged, and deduplicated. The accepted JSON schema can be found at <https://github.com/oddlama/kanidm-provision#json-schema>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.groups`

Provisioning of kanidm groups

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.groups.<name>.members`

List of kanidm entities (persons, groups, ...) which are part of this group.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.groups.<name>.overwriteMembers`

Whether the member list should be overwritten each time (true) or appended (false). Append mode allows interactive group management in addition to the declared members. Also, future member removals cannot be reflected automatically in append mode.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.groups.<name>.present`

Whether to ensure that this group is present or absent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.idmAdminPasswordFile`

Path to a file containing the idm admin password for kanidm. Do NOT use a file from the nix store here! If this is not given but provisioning is enabled, the idm_admin password will be reset on each restart.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/kanidm-idm-admin-password"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.instanceUrl`

The instance url to which the provisioning tool should connect.

**Type:** `string`

**Default:**

```nix
"https://localhost:<port from server.settings.bindaddress>"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.persons`

Provisioning of kanidm persons

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.persons.<name>.displayName`

Display name

**Type:** `string`

**Example:**

```nix
"My User"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.persons.<name>.groups`

List of groups this person should belong to.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.persons.<name>.legalName`

Full legal name

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Jane Doe"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.persons.<name>.mailAddresses`

Mail addresses. First given address is considered the primary address.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "jane.doe@example.com"
]
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.persons.<name>.present`

Whether to ensure that this person is present or absent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2`

Provisioning of oauth2 resource servers

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.enableLegacyCrypto`

Enable legacy crypto on this client. Allows JWT signing algorthms like RS256.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.enableLocalhostRedirects`

Allow localhost redirects. Only for public clients.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.allowInsecureClientDisablePkce`

Disable PKCE on this oauth2 resource server to work around insecure clients that may not support it. You should request the client to enable PKCE! Only for non-public clients.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.basicSecretFile`

The basic secret to use for this service. If null, the random secret generated by kanidm will not be touched. Do NOT use a path from the nix store here!

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/some-oauth2-basic-secret"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.claimMaps`

Adds additional claims (and values) based on which kanidm groups an authenticating party belongs to. See [Claim Maps](https://kanidm.github.io/kanidm/master/integrations/oauth2.html#custom-claim-maps) for more information.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.claimMaps.<name>.joinType`

Determines how multiple values are joined to create the claim value. See [Claim Maps](https://kanidm.github.io/kanidm/master/integrations/oauth2.html#custom-claim-maps) for more information.

**Type:** `one of "array", "csv", "ssv"`

**Default:**

```nix
"array"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.claimMaps.<name>.valuesByGroup`

Maps kanidm groups to values for the claim.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.displayName`

Display name

**Type:** `string`

**Example:**

```nix
"Some Service"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.imageFile`

Application image to display in the WebUI. Kanidm supports "image/jpeg", "image/png", "image/gif", "image/svg+xml", and "image/webp". The image will be uploaded each time kanidm-provision is run.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.originLanding`

When redirecting from the Kanidm Apps Listing page, some linked applications may need to land on a specific page to trigger oauth2/oidc interactions.

**Type:** `string`

**Example:**

```nix
"https://someservice.example.com/home"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.originUrl`

The redirect URL of the service. These need to exactly match the OAuth2 redirect target

**Type:** `string matching the pattern .*://?.*$ or non-empty (list of string matching the pattern .*://?.*$)`

**Example:**

```nix
"https://someservice.example.com/auth/login"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.preferShortUsername`

Use 'name' instead of 'spn' in the preferred_username claim

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.present`

Whether to ensure that this oauth2 resource server is present or absent.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.public`

Whether this is a public client (enforces PKCE, doesn't use a basic secret)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.removeOrphanedClaimMaps`

Whether claim maps not specified here but present in kanidm should be removed from kanidm.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.scopeMaps`

Maps kanidm groups to returned oauth scopes. See [Scope Relations](https://kanidm.github.io/kanidm/stable/integrations/oauth2.html#scope-relationships) for more information.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.provision.systems.oauth2.<name>.supplementaryScopeMaps`

Maps kanidm groups to additionally returned oauth scopes. See [Scope Relations](https://kanidm.github.io/kanidm/stable/integrations/oauth2.html#scope-relationships) for more information.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.enable`

Whether to enable the Kanidm server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.entryManagement.migrations`

Entry management (migrations) to apply to the Kanidm database. These are JSON formatted person and group records that are imported to the server on startup. Keys of this attribute set should follow the pattern `xx-name` (e.g. `00-base`, `99-accounts`), and values are the JSON representation of the migration. See [the documentation](https://kanidm.github.io/kanidm/stable/entry_management.html) for details on the record syntax.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "00-base" = {
    assertions = [
      {
        class = [
          "person"
          "account"
        ];
        displayname = "Tobias";
        id = "0ee875bd-408d-4ff9-85ca-c162f262493d";
        name = "tobias";
        state = "present";
      }
    ];
    id = "a2b58e97-0aaf-4b04-a4e4-7984616fe1df";
  };
}
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings`

Settings for Kanidm, see [the documentation](https://kanidm.github.io/kanidm/stable/server_configuration.html) and [example configuration](https://github.com/kanidm/kanidm/blob/master/examples/server.toml) for possible values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.bindaddress`

Address/port combination the webserver binds to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:8443"
```

**Example:**

```nix
"[::1]:8443"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.db_path`

Path to Kanidm database.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/kanidm/kanidm.db"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.domain`

The `domain` that Kanidm manages. Must be below or equal to the domain specified in `server.settings.origin`. This can be left at `null`, only if your instance has the role `ReadOnlyReplica`. While it is possible to change the domain later on, it requires extra steps! Please consider the warnings and execute the steps described [in the documentation](https://kanidm.github.io/kanidm/stable/domain_rename.html).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.org"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.ldapbindaddress`

Address and port the LDAP server is bound to. Setting this to `null` disables the LDAP interface.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"[::1]:636"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.log_level`

Log level of the server.

**Type:** `one of "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.online_backup.path`

Path to the output directory for backups.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/kanidm/backups"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.online_backup.schedule`

The schedule for backups in cron format.

**Type:** `string`

**Default:**

```nix
"00 22 * * *"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.online_backup.versions`

Number of backups to keep.

The default is set to `0`, in order to disable backups by default.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Example:**

```nix
7
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.origin`

The origin of your Kanidm instance. Must have https as protocol.

**Type:** `string matching the pattern ^https://.*`

**Example:**

```nix
"https://idm.example.org"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.role`

The role of this server. This affects the replication relationship and thereby available features.

**Type:** `one of "WriteReplica", "WriteReplicaNoUI", "ReadOnlyReplica"`

**Default:**

```nix
"WriteReplica"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.tls_chain`

TLS chain in pem format.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.server.settings.tls_key`

TLS key in pem format.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.unix.enable`

Whether to enable the Kanidm PAM and NSS integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.unix.settings`

Configure Kanidm unix daemon. See [the documentation](https://kanidm.github.io/kanidm/stable/integrations/pam_and_nsswitch.html#the-unix-daemon) and [example configuration](https://github.com/kanidm/kanidm/blob/master/examples/unixd) for possible values.

**Type:** `open submodule of (TOML value)`

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.unix.settings.hsm_pin_path`

Path to a HSM pin.

**Type:** `absolute path`

**Default:**

```nix
"/var/cache/kanidm-unixd/hsm-pin"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.unix.settings.kanidm.pam_allowed_login_groups`

Kanidm groups that are allowed to login using PAM.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"my_pam_group"
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)

## `services.kanidm.unix.sshIntegration`

Whether to enable Kanidm SSH keys login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/kanidm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/kanidm.nix)
