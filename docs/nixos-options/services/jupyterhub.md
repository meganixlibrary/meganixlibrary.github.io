---
title: "services.jupyterhub"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jupyterhub"
license: "MIT"
options: 17
---

# services.jupyterhub

## `services.jupyterhub.enable`

Whether to enable Jupyterhub development server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.authentication`

Jupyterhub authentication to use

There are many authenticators available including: oauth, pam, ldap, kerberos, etc.

**Type:** `string`

**Default:**

```nix
"jupyterhub.auth.PAMAuthenticator"
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.extraConfig`

Extra contents appended to the jupyterhub configuration

Jupyterhub configuration is a normal python file using Traitlets. <https://jupyterhub.readthedocs.io/en/stable/getting-started/config-basics.html>. The base configuration of this module was designed to have sane defaults for configuration but you can override anything since this is a python file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  c.SystemdSpawner.mem_limit = '8G'
  c.SystemdSpawner.cpu_limit = 2.0
''
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.host`

Bind IP JupyterHub will be listening on

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.jupyterhubEnv`

Python environment to run jupyterhub

Customizing will affect the packages available in the hub and proxy. This will allow packages to be available for the extraConfig that you may need. This will not normally need to be changed.

**Type:** `package`

**Default:**

```nix
pkgs.python3.withPackages (p: with p; [
  jupyterhub
  jupyterhub-systemdspawner
])
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.jupyterlabEnv`

Python environment to run jupyterlab

Customizing will affect the packages available in the jupyterlab server and the default kernel provided. This is the way to customize the jupyterlab extensions and jupyter notebook extensions. This will not normally need to be changed.

**Type:** `package`

**Default:**

```nix
pkgs.python3.withPackages (p: with p; [
  jupyterhub
  jupyterlab
])
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.kernels`

Declarative kernel config

Kernels can be declared in any language that supports and has the required dependencies to communicate with a jupyter server. In python's case, it means that ipykernel package must always be included in the list of packages of the targeted environment.

**Type:** `null or (attribute set of (open submodule of (JSON value)))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  python3 = let
    env = (pkgs.python3.withPackages (pythonPackages: with pythonPackages; [
            ipykernel
            pandas
            scikit-learn
          ]));
  in {
    displayName = "Python 3 for machine learning";
    argv = [
      "${env.interpreter}"
      "-m"
      "ipykernel_launcher"
      "-f"
      "{connection_file}"
    ];
    language = "python";
    logo32 = "${env}/${env.sitePackages}/ipykernel/resources/logo-32x32.png";
    logo64 = "${env}/${env.sitePackages}/ipykernel/resources/logo-64x64.png";
  };
}
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.kernels.<name>.argv`

Command and arguments to start the kernel.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "{customEnv.interpreter}"
  "-m"
  "ipykernel_launcher"
  "-f"
  "{connection_file}"
]
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.kernels.<name>.displayName`

Name that will be shown to the user.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Python 3"
"Python 3 for Data Science"
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.kernels.<name>.env`

Environment variables to set for the kernel.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  OMP_NUM_THREADS = "1";
}
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.kernels.<name>.extraPaths`

Extra paths to link in kernel directory

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
"{ examples = ${env.sitePack}/IRkernel/kernelspec/kernel.js"; }
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.kernels.<name>.language`

Language of the environment. Typically the name of the binary.

**Type:** `string`

**Example:**

```nix
"python"
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.kernels.<name>.logo32`

Path to 32x32 logo png.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${env.sitePackages}/ipykernel/resources/logo-32x32.png"
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.kernels.<name>.logo64`

Path to 64x64 logo png.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${env.sitePackages}/ipykernel/resources/logo-64x64.png"
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.port`

Port number Jupyterhub will be listening on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.spawner`

Jupyterhub spawner to use

There are many spawners available including: local process, systemd, docker, kubernetes, yarn, batch, etc.

**Type:** `string`

**Default:**

```nix
"systemdspawner.SystemdSpawner"
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)

## `services.jupyterhub.stateDirectory`

Directory for jupyterhub state (token + database)

**Type:** `string`

**Default:**

```nix
"jupyterhub"
```

**Declared in:** [nixos/modules/services/development/jupyterhub/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/jupyterhub/default.nix)
