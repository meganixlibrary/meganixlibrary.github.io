---
title: "services.outline"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.outline"
license: "MIT"
options: 75
---

# services.outline

## `services.outline.enable`

Whether to enable outline.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.enableUpdateCheck`

Have the installation check for updates by sending anonymized statistics to the maintainers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.package`

Outline package to use.

**Type:** `package`

**Default:**

```nix
pkgs.outline
```

**Example:**

```nix
pkgs.outline.overrideAttrs (super: {
  # Ignore the domain part in emails that come from OIDC. This is might
  # be helpful if you want multiple users with different email providers
  # to still land in the same team. Note that this effectively makes
  # Outline a single-team instance.
  patchPhase = ''
    sed -i 's/const domain = parts\.length && parts\[1\];/const domain = "example.com";/g' plugins/oidc/server/auth/oidc.ts
  '';
})
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.azureAuthentication`

To configure Microsoft/Azure auth, you'll need to create an OAuth Client. See [the guide](https://wiki.generaloutline.com/share/dfa77e56-d4d2-4b51-8ff8-84ea6608faa4) for details on setting up your Azure App.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.azureAuthentication.clientId`

Authentication client identifier.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.azureAuthentication.clientSecretFile`

File path containing the authentication secret.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.azureAuthentication.resourceAppId`

Authentication application resource ID.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.cdnUrl`

If using a Cloudfront/Cloudflare distribution or similar it can be set using this option. This will cause paths to JavaScript files, stylesheets and images to be updated to the hostname defined here. In your CDN configuration the origin server should be set to public URL.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.concurrency`

How many processes should be spawned. For a rough estimate, divide your server's available memory by 512.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.databaseUrl`

URI to use for the main PostgreSQL database. If this needs to include credentials that shouldn't be world-readable in the Nix store, set an environment file on the systemd service and override the `DATABASE_URL` entry. Pass the string `local` to setup a database on the local server.

**Type:** `string`

**Default:**

```nix
"local"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.debugOutput`

Set this to `http` log HTTP requests.

**Type:** `null or value "http" (singular enum)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.defaultLanguage`

The default interface language. See [translate.getoutline.com](https://translate.getoutline.com/) for a list of available language codes and their rough percentage translated.

**Type:** `one of "da_DK", "de_DE", "en_US", "es_ES", "fa_IR", "fr_FR", "it_IT", "ja_JP", "ko_KR", "nl_NL", "pl_PL", "pt_BR", "pt_PT", "ru_RU", "sv_SE", "th_TH", "vi_VN", "zh_CN", "zh_TW"`

**Default:**

```nix
"en_US"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.discordAuthentication`

To configure Discord auth, you'll need to create an application at <https://discord.com/developers/applications/>

See <https://docs.getoutline.com/s/hosting/doc/discord-g4JdWFFub6> for details on setting up your Discord app.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.discordAuthentication.clientId`

Authentication client identifier.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.discordAuthentication.clientSecretFile`

File path containing the authentication secret.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.discordAuthentication.serverId`

Restrict logins to a specific server (optional, but recommended). You can find a Discord server's ID by right-clicking the server icon, and select “Copy Server ID”.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.discordAuthentication.serverRoles`

Optionally restrict logins to a comma-separated list of role IDs

**Type:** `strings concatenated with ","`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.forceHttps`

Auto-redirect to HTTPS in production. The default is `true` but you may set this to `false` if you can be sure that SSL is terminated at an external loadbalancer.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.googleAnalyticsId`

Optionally enable Google Analytics to track page views in the knowledge base.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.googleAuthentication`

To configure Google auth, you'll need to create an OAuth Client ID at <https://console.cloud.google.com/apis/credentials>

When configuring the Client ID, add an Authorized redirect URI to `https://[publicUrl]/auth/google.callback`.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.googleAuthentication.clientId`

Authentication client identifier.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.googleAuthentication.clientSecretFile`

File path containing the authentication secret.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.group`

Group under which the service should run. If this is the default value, the group will be created.

**Type:** `string`

**Default:**

```nix
"outline"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.logo`

Custom logo displayed on the authentication screen. This will be scaled to a height of 60px.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.maximumImportSize`

The maximum size of document imports. Overriding this could be required if you have especially large Word documents with embedded imagery.

**Type:** `signed integer`

**Default:**

```nix
5120000
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication`

To configure generic OIDC auth, you'll need some kind of identity provider. See the documentation for whichever IdP you use to fill out all the fields. The redirect URL is `https://[publicUrl]/auth/oidc.callback`.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication.authUrl`

OIDC authentication URL endpoint.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication.clientId`

Authentication client identifier.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication.clientSecretFile`

File path containing the authentication secret.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication.displayName`

Display name for OIDC authentication.

**Type:** `string`

**Default:**

```nix
"OpenID"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication.scopes`

OpenID authentication scopes.

**Type:** `list of string`

**Default:**

```nix
[
  "openid"
  "profile"
  "email"
]
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication.tokenUrl`

OIDC token URL endpoint.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication.userinfoUrl`

OIDC userinfo URL endpoint.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.oidcAuthentication.usernameClaim`

Specify which claims to derive user information from. Supports any valid JSON path with the JWT payload

**Type:** `string`

**Default:**

```nix
"preferred_username"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.port`

Listening port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.publicUrl`

The fully qualified, publicly accessible URL

**Type:** `string`

**Default:**

```nix
"http://localhost:3000"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.rateLimiter.enable`

Whether to enable rate limiter for the application web server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.rateLimiter.durationWindow`

Length of a throttling window.

**Type:** `signed integer`

**Default:**

```nix
60
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.rateLimiter.requests`

Maximum number of requests in a throttling window.

**Type:** `signed integer`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.redisUrl`

Connection to a redis server. If this needs to include credentials that shouldn't be world-readable in the Nix store, set an environment file on the systemd service and override the `REDIS_URL` entry. Pass the string `local` to setup a local Redis database.

**Type:** `string`

**Default:**

```nix
"local"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.secretKeyFile`

File path that contains the application secret key. It must be 32 bytes long and hex-encoded. If the file does not exist, a new key will be generated and saved here.

**Type:** `string`

**Default:**

```nix
"/var/lib/outline/secret_key"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.sentryDsn`

Optionally enable [Sentry](https://sentry.io/) to track errors and performance.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.sentryTunnel`

Optionally add a [Sentry proxy tunnel](https://docs.sentry.io/platforms/javascript/troubleshooting/#using-the-tunnel-option) for bypassing ad blockers in the UI.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.slackAuthentication`

To configure Slack auth, you'll need to create an Application at <https://api.slack.com/apps>

When configuring the Client ID, add a redirect URL under "OAuth & Permissions" to `https://[publicUrl]/auth/slack.callback`.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.slackAuthentication.clientId`

Authentication key.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.slackAuthentication.secretFile`

File path containing the authentication secret.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.slackIntegration`

For a complete Slack integration with search and posting to channels this configuration is also needed. See here for details: <https://wiki.generaloutline.com/share/be25efd1-b3ef-4450-b8e5-c4a4fc11e02a>

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.slackIntegration.appId`

Application ID.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.slackIntegration.messageActions`

Whether to enable message actions.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.slackIntegration.verificationTokenFile`

File path containing the verification token.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp`

To support sending outgoing transactional emails such as "document updated" or "you've been invited" you'll need to provide authentication for an SMTP server.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp.fromEmail`

Sender email in outgoing mail.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp.host`

Host name or IP address of the SMTP server.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp.passwordFile`

File path containing the password to authenticate with.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp.port`

TCP port of the SMTP server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp.replyEmail`

Reply address in outgoing mail.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp.secure`

Use a secure SMTP connection.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp.tlsCiphers`

Override SMTP cipher configuration.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.smtp.username`

Username to authenticate with.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.sslCertFile`

File path that contains the Base64-encoded certificate for HTTPS termination. This is only required if you do not use an external reverse proxy. See [the documentation](https://wiki.generaloutline.com/share/dfa77e56-d4d2-4b51-8ff8-84ea6608faa4).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.sslKeyFile`

File path that contains the Base64-encoded private key for HTTPS termination. This is only required if you do not use an external reverse proxy. See [the documentation](https://wiki.generaloutline.com/share/dfa77e56-d4d2-4b51-8ff8-84ea6608faa4).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage`

To support uploading of images for avatars and document attachments an s3-compatible storage can be provided. AWS S3 is recommended for redundancy however if you want to keep all file storage local an alternative such as [garage](https://garagehq.deuxfleurs.fr/) can be used. Local filesystem storage can also be used.

A more detailed guide on setting up storage is available [here](https://docs.getoutline.com/s/hosting/doc/file-storage-N4M0T6Ypu7).

**Type:** `submodule`

**Example:**

```nix
{
  accessKey = "...";
  secretKeyFile = "/somewhere";
  uploadBucketUrl = "https://garage.example.com";
  uploadBucketName = "outline";
  region = "us-east-1";
}
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.accelerateUrl`

URL for AWS S3 [transfer acceleration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.accessKey`

S3 access key.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.acl`

ACL setting.

**Type:** `string`

**Default:**

```nix
"private"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.forcePathStyle`

Force S3 path style.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.localRootDir`

If `storageType` is `local`, this sets the parent directory under which all attachments/images go.

**Type:** `string`

**Default:**

```nix
"/var/lib/outline/data"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.region`

AWS S3 region name.

**Type:** `string`

**Default:**

```nix
"xx-xxxx-x"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.secretKeyFile`

File path that contains the S3 secret key.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.storageType`

File storage type, it can be local or s3.

**Type:** `one of "local", "s3"`

**Default:**

```nix
"s3"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.uploadBucketName`

Name of the bucket where uploads should be stored.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.uploadBucketUrl`

URL endpoint of an S3-compatible API where uploads should be stored.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.storage.uploadMaxSize`

Maxmium file size for uploads.

**Type:** `signed integer`

**Default:**

```nix
26214400
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.user`

User under which the service should run. If this is the default value, the user will be created, with the specified group as the primary group.

**Type:** `string`

**Default:**

```nix
"outline"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)

## `services.outline.utilsSecretFile`

File path that contains the utility secret key. If the file does not exist, a new key will be generated and saved here.

**Type:** `string`

**Default:**

```nix
"/var/lib/outline/utils_secret"
```

**Declared in:** [nixos/modules/services/web-apps/outline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/outline.nix)
