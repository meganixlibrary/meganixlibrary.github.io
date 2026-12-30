---
title: "programs.mcp"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mcp.html"
license: "MIT"
options: 8
---

# programs.mcp

## `programs.mcp.enable`

Whether to enable mcp.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mcp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcp.nix)

## `programs.mcp.servers`

MCP server configurations written to `$XDG_CONFIG_HOME/mcp/mcp.json`.

Each server is either a local (stdio) server via `command` or a remote (HTTP/SSE) server via `url`.

Besides declared options, arbitrary MCP fields are allowed.

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  everything = {
    command = "npx";
    args = [ "-y" "@modelcontextprotocol/server-everything" ];
  };
  context7 = {
    url = "https://mcp.context7.com/mcp";
    headers.CONTEXT7_API_KEY = "{env:CONTEXT7_API_KEY}";
  };
  codeberg = {
    command = "/path/to/forgejo-mcp";
    args = [ "transport" "stdio" "--url" "https://codeberg.org" ];
    env.FORGEJO_ACCESS_TOKEN.file = "/run/secrets/codeberg_token";
  };
}
```

**Declared in:** [home-manager/modules/programs/mcp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcp.nix)

## `programs.mcp.servers.<name>.enabled`

Whether this MCP server is enabled.

If this option and `disabled` are both set, they must satisfy `enabled == !disabled`.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/mcp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcp.nix)

## `programs.mcp.servers.<name>.args`

Arguments passed to `command`. Only valid for local servers.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-y"
  "@modelcontextprotocol/server-everything"
]
```

**Declared in:** [home-manager/modules/programs/mcp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcp.nix)

## `programs.mcp.servers.<name>.command`

Executable for a local (stdio) MCP server. Mutually exclusive with `url`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"npx"
```

**Declared in:** [home-manager/modules/programs/mcp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcp.nix)

## `programs.mcp.servers.<name>.env`

Environment variables set when spawning the MCP server. Each value is either a literal string or a file reference (`{ file = "/path"; }`).

File references behave differently depending on the consumer:

- Clients that understand the `{file:…}` syntax (e.g. opencode) receive the path as a substitution token.
- Other clients receive a generated wrapper script that reads the secret at startup instead.

Only valid for local servers.

**Type:** `attribute set of (string or (submodule))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  API_BASE_URL = "https://api.example.com";
  FORGEJO_ACCESS_TOKEN.file = "/run/secrets/forgejo_token";
}
```

**Declared in:** [home-manager/modules/programs/mcp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcp.nix)

## `programs.mcp.servers.<name>.headers`

HTTP headers for requests to a remote MCP server. Only valid for remote servers.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ MY_API_KEY = "{env:MY_API_KEY}"; }
```

**Declared in:** [home-manager/modules/programs/mcp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcp.nix)

## `programs.mcp.servers.<name>.url`

HTTP(S) endpoint for a remote (SSE/HTTP) MCP server. Mutually exclusive with `command`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://mcp.context7.com/mcp"
```

**Declared in:** [home-manager/modules/programs/mcp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcp.nix)
