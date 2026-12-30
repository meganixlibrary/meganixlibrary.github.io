---
title: "services.github-runners"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.github-runners"
license: "MIT"
options: 29
---

# services.github-runners

## `services.github-runners`

Multiple GitHub Runners.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  runner1 = {
    enable = true;
    name = "runner1";
    tokenFile = "/secrets/token1";
    url = "https://github.com/owner/repo";
  };
  runner2 = {
    enable = true;
    name = "runner2";
    tokenFile = "/secrets/token2";
    url = "https://github.com/owner/repo";
  };
}
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.enable`

Whether to enable GitHub Actions runner.

Note: GitHub recommends using self-hosted runners with private repositories only. Learn more here: [About self-hosted runners](https://docs.github.com/en/actions/hosting-your-own-runners/about-self-hosted-runners).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.package`

The github-runner package to use.

**Type:** `package`

**Default:**

```nix
pkgs.github-runner
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.count`

Number of identical runner instances to create.

Without `orgs`, this fans the single entry (using the entry-level `url`) out into `count` runner services: `github-runner-<name>` for `count == 1` (unchanged) and `github-runner-<name>-<n>` for `count > 1`. Each instance registers under a distinct runner name.

With `orgs`, this is the default replica count for every org that does not set its own; see `orgs.<name>.count`.

Pairs well with `ephemeral`.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1
```

**Example:**

```nix
4
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.ephemeral`

If enabled, causes the following behavior:

- Passes the `--ephemeral` flag to the runner configuration script
- De-registers and stops the runner with GitHub after it has processed one job
- On stop, systemd wipes the runtime directory (this always happens, even without using the ephemeral option)
- Restarts the service after its successful exit
- On start, wipes the state directory and configures a new runner

You should only enable this option if `tokenFile` points to a file which contains a personal access token (PAT). If you're using the option with a registration token, restarting the service will fail as soon as the registration token expired.

Changing this option triggers a new runner registration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.extraEnvironment`

Extra environment variables to set for the runner, as an attrset.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GIT_CONFIG = "/path/to/git/config";
}
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.extraLabels`

Extra labels in addition to the default (unless disabled through the `noDefaultLabels` option).

Changing this option triggers a new runner registration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "nixos" ]
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.extraPackages`

Extra packages to add to `PATH` of the service to make them available to workflows.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.githubApp`

Authenticate the runner using a GitHub App installation instead of a `tokenFile`. Exactly one of `tokenFile` and `githubApp` must be set.

On every start the service derives a short-lived installation access token from the App's private key, uses it to fetch a fresh runner registration token and registers the runner with it. This avoids storing a long-lived personal access token on the host and pairs well with `ephemeral` runners.

The App needs read and write access to the "self-hosted runners" administration of the organisation (or repository) given in `url`, and must be installed on the `login` below.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  id = 123456;
  login = "my-org";
  privateKeyFile = "/run/secrets/github-app.pem";
}
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.githubApp.id`

The GitHub App's ID (the numeric `App ID`, not the client ID).

**Type:** `signed integer`

**Example:**

```nix
123456
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.githubApp.login`

The organisation (or user) login the GitHub App is installed on. Used to look up the App installation and, for organisation-wide runners, as the registration scope.

Mandatory unless `orgs` is used, in which case the login is taken from each `orgs.<name>.login` instead and this option is ignored.

Changing this option triggers a new runner registration.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"my-org"
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.githubApp.privateKeyFile`

The full path to a file containing the GitHub App's PEM-encoded private key. The file should be deployed as a secret and is never copied into the Nix store.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/github-app.pem"
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.group`

Group under which to run the service.

The effect of this option depends on the value of the `user` option:

- `group == null` and `user == null`: The service runs with a dynamically allocated user and group.
- `group == null` and `user != null`: The service runs as the given user and its default group.
- `group != null` and `user == null`: This configuration is invalid. In this case, the service would use the given group but run as root implicitly. If this is really what you want, set `user = "root"` explicitly.

**Type:** `null or string`

**Default:**

```nix
groupname
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.name`

Name of the runner to configure. If null, defaults to the hostname.

Changing this option triggers a new runner registration.

**Type:** `null or string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"nixos"
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.noDefaultLabels`

Disables adding the default labels. Also see the `extraLabels` option.

Changing this option triggers a new runner registration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.nodeRuntimes`

List of Node.js runtimes the runner should support.

**Type:** `non-empty (list of value "node24" (singular enum))`

**Default:**

```nix
[
  "node24"
]
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.orgs`

Organisations (or repositories) to serve from this entry.

When set, the entry fans out into one systemd service per runner named `github-runner-<name>-<org>-<n>`, where `<org>` is the attribute name and `<n>` ranges over the per-org `count`. The entry-level `githubApp`/`tokenFile` is shared across every org; only the App `login` changes per org (defaulting to the attribute name), so a single GitHub App installed on multiple orgs serves all of them.

Leaving this empty (the default) keeps the single-runner behaviour: the entry-level `url`, `name` and auth, fanned out by the entry-level `count`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  org-a.count = 12;
  org-b = {
    count = 2;
    extraLabels = [ "org-b" ];
  };
}
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.orgs.<name>.count`

Number of identical runner instances to create for this org. Defaults to the entry-level `count`. Each gets its own systemd service named `github-runner-<name>-<org>-<n>` and registers under a distinct runner name. Pairs well with `ephemeral`.

**Type:** `positive integer, meaning >0`

**Default:**

the entry-level `count`

**Example:**

```nix
4
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.orgs.<name>.extraLabels`

Extra labels added, on top of the entry-level `extraLabels`, only to this org's runners.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "org-a" ]
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.orgs.<name>.login`

GitHub login (org or user) the shared `githubApp` is installed on. Defaults to the attribute name. Ignored when authenticating via `tokenFile`.

**Type:** `string`

**Default:**

```nix
${name}
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.orgs.<name>.url`

URL of the organisation (or repository) to connect to. Defaults to the GitHub URL derived from the attribute name.

**Type:** `string`

**Default:**

```nix
"https://github.com/${name}"
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.replace`

Replace any existing runner with the same name.

Without this flag, registering a new runner with the same name fails.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.runnerGroup`

Name of the runner group to add this runner to (defaults to the default runner group).

Changing this option triggers a new runner registration.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.serviceOverrides`

Modify the systemd service. Can be used to, e.g., adjust the sandboxing options. See [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) for more options.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ProtectHome = false;
  RestrictAddressFamilies = [
    "AF_PACKET"
  ];
}
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.tokenFile`

The full path to a file which contains either

- a fine-grained personal access token (PAT),
- a classic PAT
- or a runner registration token

Exactly one of `tokenFile` and `githubApp` must be set. Use `githubApp` to authenticate via a GitHub App installation instead of a token file.

Changing this option or the `tokenFile`’s content triggers a new runner registration.

We suggest using the fine-grained PATs. A runner registration token is valid only for 1 hour after creation, so the next time the runner configuration changes this will give you hard-to-debug HTTP 404 errors in the configure step.

The file should contain exactly one line with the token without any newline. (Use `echo -n '…token…' > …token file…` to make sure no newlines sneak in.)

If the file contains a PAT, the service creates a new registration token on startup as needed. If a registration token is given, it can be used to re-register a runner of the same name but is time-limited as noted above.

For fine-grained PATs:

Give it "Read and Write access to organization/repository self hosted runners", depending on whether it is organization wide or per-repository. You might have to experiment a little, fine-grained PATs are a `beta` Github feature and still subject to change; nonetheless they are the best option at the moment.

For classic PATs:

Make sure the PAT has a scope of `admin:org` for organization-wide registrations or a scope of `repo` for a single repository.

For runner registration tokens:

Nothing special needs to be done, but updating will break after one hour, so these are not recommended.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/github-runner/nixos.token"
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.tokenType`

Type of token to use for runner registration.

An access token is a personal access token or any other kind of GitHub token that starts with `ghp_`, `gho_`, etc prefix. It is passed as `--pat` to the runner config script.

A registration token is an unprefixed string generated by the "Add new self-hosted runner" page. It is passed as `--token` to runner config script.

The default `auto` attempts to detect the token type automatically based on its format.

**Type:** `one of "auto", "access", "registration"`

**Default:**

```nix
"auto"
```

**Example:**

```nix
"registration"
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.url`

Repository to add the runner to.

Changing this option triggers a new runner registration.

IMPORTANT: If your token is org-wide (not per repository), you need to provide a github org link, not a single repository, so do it like this `https://github.com/nixos`, not like this `https://github.com/nixos/nixpkgs`. Otherwise, you are going to get a `404 NotFound` from `POST https://api.github.com/actions/runner-registration` in the configure script.

Mandatory unless `orgs` is used, in which case the URL is taken from each `orgs.<name>.url` instead and this option is ignored.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://github.com/nixos/nixpkgs"
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.user`

User under which to run the service.

If this option and the `group` option is set to `null`, the service runs as a dynamically allocated user.

Also see the `group` option for an overview on the effects of the `user` and `group` settings.

**Type:** `null or string`

**Default:**

```nix
username
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)

## `services.github-runners.<name>.workDir`

Working directory, available as `$GITHUB_WORKSPACE` during workflow runs and used as a default for [repository checkouts](https://github.com/actions/checkout). The service cleans this directory on every service start.

A value of `null` will default to the systemd `RuntimeDirectory`.

Changing this option triggers a new runner registration.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/continuous-integration/github-runner/options.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/github-runner/options.nix)
