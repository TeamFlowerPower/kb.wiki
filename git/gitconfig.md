# Introduction

The `.gitconfig` file**s** provide options in order to configure the `git` toolchain and workflows.

# `.gitconfig` file locations

There are three ways of how to set `git` configurations. See it as different scopes. Types are:

1. System config (`--system`); applies to entire machine and all users)
2. User config (`--global`)
3. Repo-specific config (in local repo (in `.git/config`))

## Finding our git files

There are some default locations but the easiest way ist to use `git config --list --show-origin` (all files named `.gitconfig` are of our interest).

# Interesting `.gitconfig` options
## Set editor

Example of adding [Notepad++](https://notepad-plus-plus.org/) as editor in Windows:

```ini
[core]
    editor = "'C:/Program Files (x86)/Notepad++/notepad++.exe' -multiInst -nosession"	# pay attention on the single and double quotes; these are important (also their order)

    # or also
    editor = 'vim'

    # or for sublime
    editor = 'subl'
```

## Enable long path names (Windows)
Path names are restricted to a certain length (`4096 Bytes` by `git`; `260 Bytes` by the *Windows* restriction). Therefore you can set the `longpath` option:

```ini
[core]
	longpaths = true
```

## Adding a proxy and timeout

```ini
[user]
	name = Master Git
	email = master.git@bestboy.org
[http]
	proxy = http://bestboy:@192.0.2.150:3128
[https]
	proxy = http://bestboy:@192.0.2.150:3128
[credential]
	helper = cache --timeout=3600
```

# References
* http://stackoverflow.com/a/17756808/4773274
* http://stackoverflow.com/a/35670933/4773274
* http://stackoverflow.com/a/22575737/4773274