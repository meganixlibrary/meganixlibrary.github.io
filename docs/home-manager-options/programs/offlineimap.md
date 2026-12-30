---
title: "programs.offlineimap"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/offlineimap.html"
license: "MIT"
options: 6
---

# programs.offlineimap

## `programs.offlineimap.enable`

Whether to enable OfflineIMAP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `programs.offlineimap.package`

The offlineimap package to use. Can be used to specify extensions.

**Type:** `package`

**Default:**

```nix
pkgs.offlineimap
```

**Example:**

```nix
pkgs.offlineimap.overridePythonAttrs ( old: {
  dependencies = old.dependencies
    ++ (with pkgs.python3Packages; [
      requests-oauthlib xdg gpg]);
})
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `programs.offlineimap.extraConfig.default`

Extra configuration options added to the `DEFAULT` section.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gmailtrashfolder = "[Gmail]/Papierkorb";
}
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `programs.offlineimap.extraConfig.general`

Extra configuration options added to the `general` section.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  maxage = 30;
  ui = "blinkenlights";
}
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `programs.offlineimap.extraConfig.mbnames`

Extra configuration options added to the `mbnames` section.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  filename = "~/.config/mutt/mailboxes";
  footer = "'\\n'";
  header = "'mailboxes '";
  peritem = "'+%(accountname)s/%(foldername)s'";
  sep = "' '";
}
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)

## `programs.offlineimap.pythonFile`

Python code that can then be used in other parts of the configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  import subprocess
  
  def get_pass(service, cmd):
      return subprocess.check_output(cmd, )
''
```

**Declared in:** [home-manager/modules/programs/offlineimap](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/offlineimap)
