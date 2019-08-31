
# `rsync`
Sync and/or backup files.

Add `$(date +%Y%m%d)` in path for **timestamp** (ex. `outputFile=/var/my-backup-$(date +%Y%m%d).tgz`)

# Linux
```bash
rsync -acAXvPt "$sourceFolder" "$backupFolder"
```

# Windows (-> NTFS, FAT32 filesystems)
```bash
rsync -rlcvPt "$sourceFolder" "$backupFolder"
```

# Options
`rsync` will only delete files in the backup folder if and only if `--delete` is stated!

* `-a`: archive mode (= shortcut for `--recursive` `--links` (cp symlinks) `--perms` (preserve permissions) `--group` (preserve group) `--owner` (preserve owner, `su` only) `--devices` `--specials` `--acls` (preserve ACLs) `--xattrs` (preserve extended attributes)); excludes `--hard-links` (preserve hard links)
* `-A`: preseve access control lists (Linux permission management) (--acls)
* `-X`: preserve extended attributes (--xattrs)
* `-v`: verbose output (--verbose)
* `-P`: progress (--progress)
* `-t`: preserve modification times (--times)
* `-c`: compare based on checksum (not mod-time & size)

# Useful additions
* `--include ""` : `""` can contain a string with wildcards
* `--exclude ""` : `""` can contain a string with wildcards >> normally you want this combined with include like: `--include "*starwars*" -- exclude "*"` >> include starwars but exclude everything else

Note: include never examines the contents of that directory

* `--delete` : compare source and backup directory; deletes files in backup directory if those are not present (any more) in the source directory

* `-u`: skip files that are newer on the receiver (`--update`)
* `-W`, --whole-file
With this option the incremental `rsync` algorithm is not used and the whole file is sent as-is instead.
Transfer can be faster when the **bandwidth** between the source and target **machines is higher than** the **bandwidth to disk** (especially when the "disk" is actually a networked file system).
This is the default when both the source and target are on the local machine.

> Extended and complete explanation here: http://ss64.com/bash/rsync_options.html