---
title: "Maven"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Maven"
license: "GFDL-1.3-or-later"
aliases: ["Apache Maven"]
categories: ["Apache"]
revision: 888223
updated: "2026-10-18"
---

# Maven

> **This article or section needs expansion.** **Reason:** This page is still under active development, content within this page could change. (Discuss in [Talk:Maven](https://wiki.archlinux.org/title/Talk:Maven))

> **This article or section is being considered for removal.** **Reason:** Duplicate information in page should be removed, and instead linked to the articles provided by maven, unless otherwise expanded upon (Discuss in [Talk:Maven](https://wiki.archlinux.org/title/Talk:Maven))

[Maven](https://maven.apache.org/) is a build automation tool used by Java developers to compile, build and deploy code, documentation and libraries.

> **Note:** This page is not meant to be a guide on how to code, or how to use the Java programming language, it is targeted at those who are using Maven, which is used a lot within the AUR.

## Installation

[Install](Help/Reading.md#installation-of-packages) [maven](https://archlinux.org/packages/?name=maven).

## Configuration

### Creating a new project

Maven provides [Archetypes](https://maven.apache.org/guides/introduction/introduction-to-archetypes.html) which are project structures which are pulled from Maven repositories.

To create a new project, you can use the following command:

```
$ mvn archetype:generate
```

This will bring up a interactive prompt within the command line, allowing you to chose which archetype to use to create your project.

> **Note:** IDEs such as [eclipse-java-bin](https://aur.archlinux.org/packages/eclipse-java-bin/) (AUR) and [intellij-idea-community-edition](https://archlinux.org/packages/?name=intellij-idea-community-edition) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): replaced by [intellij-idea-oss](https://archlinux.org/packages/?name=intellij-idea-oss)\] wrap the maven utility within their GUI, consult the documentation for your respective IDE instead of using the commands above.

### Without interactive prompt

You can also create a mvn project without the interactive prompt. Java uses [Reverse Domain Name Notation](https://en.wikipedia.org/wiki/Reverse_domain_name_notation) when grouping packages, for example if your domain name is `example.com` your `groupid` would be `com.example`, your `artifactId` should be the name of your project in all lowercase.

```
$ mvn -B archetype:generate -DgroupId=com.example  -DartifactId=example -DarchetypeArtifactId=maven-archetype-quickstart
```

> **Note:** The `-B` flag is used to run mvn in non-interactive (batch) mode

This will create the entire project layout for you, and gives you a basic `pom.xml` file to start out with, which can be modified or added to as needed.

### Contributing to an existing maven project

Maven should automatically fetch its indexes,

## Creating the maven wrapper

Maven allows for the creation of a maven wrapper similar to [Gradle](List_of_applications/Utilities/development.md#build-automation), this prevents version mismatch between different developers as the wrapper ensures the same version is used by any developer which is working on the project.

To create the maven wrapper, use the following command within the root directory of the project:

```
$ mvn -N wrapper:wrapper -Dmaven=version
```

> **Note:** The `-N` flag is used to non-recursively create the wrapper, it will only create the wrapper for the root project, not any of the sub-projects which is important within a project containing sub-projects.

Replace `version` with the desired maven version for the wrapper to use, this is often going to be the latest version of maven, see [maven](https://archlinux.org/packages/?name=maven) to find the current latest version of maven.

> **Note:** Once the wrapper is installed within a project, maven no longer needs to be installed on your system (it is unadvised to uninstall it, it should be left and not used) in order to compile the project, you should always call the maven wrapper within the project.

## Tips and tricks

### Creating a Maven repository

A lot of developers rely on publicly hosted Maven repositories to deploy their projects to (such as libraries, plugins and archetypes). For a lot of people this would have privacy concerns. Good news, you can host your own. Software which hosts maven repositories are collectively known as **Maven Artifact Managers** or **Maven Repository Managers**, however any web server can act as a Maven Repository.

There are **MANY** Maven Artifact Managers available:

- [Reposilite](Reposilite.md) - Free and open source maven artifact manager, written in Java.
- [Archiva](https://archiva.apache.org/) - Open source maven artifact manager, written in Java, provided by the Apache team.
- [Gitea](Gitea.md) - Open source git server, provides builtin package deployment, supporting Java (Maven).
- [ProGet](https://inedo.com/proget) - Proprietary maven artifact manager, designed for enterprise deployments.
- [JFrog Artifactory](https://jfrog.com) - Comes in two editions, see below:
  - [Community edition](https://jfrog.com/community/open-source/) - Open source maven artifact manager, designed for non-commercial use.
  - [Pro edition](https://jfrog.com/artifactory/) - Proprietary maven artifact manager, designed for commercial use.
- [Sonatype Nexus](https://www.sonatype.com/) - Comes in two editions, see below:
  - [OSS edition](https://www.sonatype.com/products/repository-oss-download) - Open source maven artifact manager, designed for non-commercial use.
  - [Pro edition](https://www.sonatype.com/products/nexus-repository) - Proprietary maven artifact manager, designed for commercial use.

Any of the above can be used to self-host your own Maven repository, the proprietary (commercial) products are non-free and require a licence in order to use.

#### Using nginx

A web server, such as [Nginx](Nginx.md) can be used to host a maven repository. Be aware in the difference in terminology however, this will **not** be a repository manager, it will just be the repository portion, all management will have to be done manually through command line, or directly editing the structure of the repository. Other web servers may be used, however they must support the [WebDAV protocol](https://en.wikipedia.org/wiki/WebDAV).

For this guide we will be using `/var/repository` as the directory of choice for the storage of the artifacts.

Ensure that the permissions are set correctly:

```
# chmod 750 /var/repository
# chown http:http /var/repository
```

For this example, we will not allow any user which is not in the "http" group to view the contents of the repository. This should be good for most cases, as files will be pushed through maven, and not directly added by you.

Next, ensure you have followed the installation steps within [Nginx](Nginx.md) before continuing with this guide.

Next, add the following configuration for nginx:

`/etc/nginx/sites-enabled/maven`
```
server {
    listen 80;
    server_name your.domain.name;

    location / {
        root /var/repository;
        create_full_put_path on;
        autoindex on;
        dav_methods PUT DELETE MKCOL COPY MOVE;
        dav_access user:rw group:rw;

        limit_except GET {
                auth_basic "Restricted Area";
                auth_basic_user_file /etc/nginx/.htpasswd;
        }
    }
}
```

The above example does not provide TLS encryption. This is useful for local maven repositories, however if you want to deploy your repository to be accessed by others, you should use TLS encryption (see below configuration).

`/etc/nginx/sites-enabled/maven`
```
server {
    listen 443 ssl;
    server_name your.domain.name;
    
    ssl_certificate /path/to/your/fullchain;
    ssl_key /path/to/your/key;

    location / {
        root /var/repository;
        create_full_put_path on;
        autoindex on;
        dav_methods PUT DELETE MKCOL COPY MOVE;
        dav_access user:rw group:rw;

        limit_except GET {
                auth_basic "Restricted Area";
                auth_basic_user_file /etc/nginx/.htpasswd;
        }
    }
}
```

Set the following values:

- `server_name` to your hostname you wish to use for your maven repository, if you are running this on a LAN, you can use `localhost` and the repository will be accessible by entering the local IP of the server into your web browser.
- `ssl_certificate` to the path of your fullchain certificate.
- `ssl_certificate_key` to the path of your certificate key.

The `limit_except GET` section of the nginx configuration prevents unauthorised users from pushing their dependencies to your repository, we will be using BASIC authentication with nginx for this example. BASIC authentication is **only** secure if HTTPS is used, thus you should not use BASIC auth over HTTP as the password will be leaked.

To aid in creating the `.htpasswd` file, we will be using [htpasswd(1)](https://man.archlinux.org/man/htpasswd.1) provided by the [apache](https://archlinux.org/packages/?name=apache) package.

```
# htpasswd -c /etc/nginx/.htpasswd username
```

You will then be prompted to enter a password, this password will be saved against the username you specified within the command.

The user you just created is now authorised to push artifacts to the repository.

Now lets set the permissions for the file:

```
# chmod 640 .htpasswd
```

This will prevent any other users from reading the content of .htpasswd, which would potentially cause a security breach (bare in mind the passwords are hashed, but this should not be relied upon).

Next we need to configure Maven so that it is able to push to the mirror, on the system you would like to push from, and logged in as the user you would like to grant permission to the repository, create and edit the following file `$HOME/.m2/settings.xml`.

You will now need the base64 representation of the username and password to add to the HTTP headers for authentication using the following command:

```
$ echo -n "username:password" | base64
```

The returned value is your basic authentication token for your repository.

> **Note:** The `-n` flag is mandatory to prevent the newline character (\n) from being included, which will cause authentication failure.

You must replace `username` with the username you used when you created `.htpasswd` and replace `password` with the password you entered when prompted to create a password. Both the username and password must be separated by ":".

Now add the following to your maven `settings.xml`:

`$HOME/.m2/settings.xml`
```
<settings>
  <servers>
    <server>
      <id>some-id</id>
      <configuration>
        <httpHeaders>
          <property>
            <name>Authorization</name>
            <value>Basic token</value>
          </property>
        </httpHeaders>
      </configuration>
    </server>
  </servers>
</settings>
```

Replace `some-id` with the desired id for your repository, this is used to identify the configuration values set within settings.yml for the repository, with the `pom.xml` within your codebases. Then you need to replace `token` with the token you created from the base64 command above.

You should now have permission to push new builds to your repository, once pushed using `mvn publish` people will be able to pull your artifacts from your repository. (No authentication is needed for pulling of artifacts, only pushing).
