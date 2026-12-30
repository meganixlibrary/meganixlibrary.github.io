---
title: "JDBC and MySQL"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/JDBC_and_MySQL"
license: "GFDL-1.3-or-later"
categories: ["Development"]
revision: 758588
updated: "2022-12-02"
---

# JDBC and MySQL

This document describes how to set up your Arch system so that MySQL databases can be accessed via Java programs.

## Installation

### Installing MySQL

[Install](Help/Reading.md#installation-of-packages) a [MySQL](MySQL.md) implementation.

To allow for network access, make sure that `/etc/mysql/my.cnf` has the following line commented out, as shown here:

```
#skip-networking
```

Your MySQL version may use the following line instead to restrict network access:

```
bind-address = *
```

Then, start the MySQL [service](Systemd.md).

### Installing JDBC

Install a JDBC driver according to your MySQL variant:

- [mariadb-jdbc](https://aur.archlinux.org/packages/mariadb-jdbc/) (AUR) - for the Arch Linux endorsed server
- [mysql-connector-java](https://aur.archlinux.org/packages/mysql-connector-java/) (AUR) - for the Oracle variant

## Testing

To access MySQL's command line tool, run:

```
$ mysql
```

### Creating the test database

The following commands create a database *test*, and grant all privileges to user *foo* identified by password *bar*. Change the variables at your discretion.

```
create database test;
grant all privileges on test.* to foo@localhost identified by "bar";
flush privileges;
```

Afterwards, use `Ctrl + d` to exit the command line tool.

### Creating the test program

Use a text editor to create the file `DBDemo.java` with the following code in it. You will need to change the username and password accordingly.

```
import java.sql.*;

public class DBDemo {
  public static void main(String[] args) throws SQLException, ClassNotFoundException {
    // Load the JDBC driver
    Class.forName("org.mariadb.jdbc.Driver");
    System.out.println("Driver loaded");

    // Try to connect
    Connection connection = DriverManager.getConnection
      ("jdbc:mariadb://localhost/test", "foo", "bar");

    System.out.println("It works!");

    connection.close();
  }
}
```

If using Oracle MySQL (as opposed to MariaDB), the above class name should be set to `com.mysql.jdbc.Driver`.

### Running the program

To compile and run the program (you will need [jre-openjdk](https://archlinux.org/packages/?name=jre-openjdk)), execute:

```
$ javac DBDemo.java
$ java -classpath /usr/share/java/mariadb-jdbc/mariadb-java-client.jar:. DBDemo
```

If all was configured correctly, you should see:

```
Driver loaded
It works!
```
