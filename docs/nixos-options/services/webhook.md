---
title: "services.webhook"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.webhook"
license: "MIT"
options: 16
---

# services.webhook

## `services.webhook.enable`

Whether to enable [Webhook](https://github.com/adnanh/webhook), a server written in Go that allows you to create HTTP endpoints (hooks), which execute configured commands for any person or service that knows the URL .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.enableTemplates`

Enable the generated hooks file to be parsed as a Go template. See [the documentation](https://github.com/adnanh/webhook/blob/master/docs/Templates.md) for more information.

**Type:** `boolean`

**Default:**

```nix
hooksTemplated != {}
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.package`

The webhook package to use.

**Type:** `package`

**Default:**

```nix
pkgs.webhook
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.environment`

Extra environment variables passed to webhook.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.extraArgs`

These are arguments passed to the webhook command in the systemd service. You can find the available arguments and options in the [documentation](https://github.com/adnanh/webhook/blob/master/docs/Webhook-Parameters.md).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-secure"
]
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.group`

Webhook will be run under this group.

If set, you must create this group yourself!

**Type:** `string`

**Default:**

```nix
"webhook"
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.hooks`

The actual configuration of which hooks will be served.

Read more on the [project homepage](https://github.com/adnanh/webhook#configuration) and on the [hook definition](https://github.com/adnanh/webhook/blob/master/docs/Hook-Definition.md) page. At least one hook needs to be configured.

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  echo = {
    execute-command = "echo";
    response-message = "Webhook is reachable!";
  };
  redeploy-webhook = {
    command-working-directory = "/var/webhook";
    execute-command = "/var/scripts/redeploy.sh";
  };
}
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.hooks.<name>.execute-command`

The command that should be executed when the hook is triggered.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.hooks.<name>.id`

The ID of your hook. This value is used to create the HTTP endpoint (`protocol://yourserver:port/prefix/${id}`).

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.hooksTemplated`

Same as `hooks`, but these hooks are specified as literal strings instead of Nix values, and hence can include [template syntax](https://github.com/adnanh/webhook/blob/master/docs/Templates.md) which might not be representable as JSON.

Template syntax requires the `enableTemplates` option to be set to `true`, which is done by default if this option is set.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  echo-template = ''
    {
      "id": "echo-template",
      "execute-command": "echo",
      "response-message": "{{ getenv "MESSAGE" }}"
    }
  '';
}
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.ip`

The IP webhook should serve hooks on.

The default means it can be reached on any interface if `openFirewall = true`.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.openFirewall`

Open the configured port in the firewall for external ingress traffic. Preferably the Webhook server is instead put behind a reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.port`

The port webhook should be reachable from.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9000
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.urlPrefix`

The URL path prefix to use for served hooks (`protocol://yourserver:port/${prefix}/hook-id`).

**Type:** `string`

**Default:**

```nix
"hooks"
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.user`

Webhook will be run under this user.

If set, you must create this user yourself!

**Type:** `string`

**Default:**

```nix
"webhook"
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)

## `services.webhook.verbose`

Whether to show verbose output.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/webhook.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/webhook.nix)
