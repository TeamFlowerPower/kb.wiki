# [`rsync`](https://linux.die.net/man/1/rsync)
Sync and/or backup files. This is also very useful if you need to copy/update in increments and have automatic checks about the diff.


## Options
`rsync` will only delete files in the backup folder if and only if `--delete` is stated!

* `-a`: archive mode = shortcut for:
    * `--recursive`
    * `--links` (cp symlinks)
    * `--perms` (preserve permissions)
    * `--group` (preserve group)
    * `--owner` (preserve owner, `su` only)
    * `--devices`
    * `--specials`
    * `-A`/`--acls` (preserve ACLs)
    * `-X`/`--xattrs` (preserve extended attributes)
    * `-a` excludes `--hard-links` (preserve hard links)
* `-c`: compare based on checksum (not mod-time & size)
* `-A`: preseve access control lists (Linux permission management) (`--acls`)
* `-X`: preserve extended attributes (`--xattrs`)
* `-v`: verbose output (`--verbose`)
* `-P`: progress (`--progress`)
* `-t`: preserve modification times (`--times`)
* `--include "filePattern"
    * Example for recursive pattern: `--include "somePath**"
* `--exclude "filePattern"

## Options - useful additions
* `--include ""` : `""` can contain a string with wildcards
* `--exclude ""` : `""` can contain a string with wildcards >> normally you want this combined with include like: `--include "*starwars*" -- exclude "*"` >> include starwars but exclude everything else
* Compression
    * `-z`: Enable compression
    * `--zc=lz4` [opt]: Compression method
    * `--zl=7` [opt]: Compression factor
* `--bwlimit=2000`: Limit bandwith to value in kbps (small bursts may occur wich might overshoot)


Note: include never examines the contents of that directory

* `--delete` : compare source and backup directory; deletes files in backup directory if those are not present (any more) in the source directory

* `-u`: skip files that are newer on the receiver (`--update`)
* `-W`, `--whole-file`: do not use the incremental `rsync` algorithm; the whole file is sent as-is instead.
Faster when the **bandwidth** between source and target **machines is higher than** the **bandwidth to disk** (especially when the "disk" is actually a networked file system). **This is the default when both the source and target are on the local machine.**

> Extended and complete explanation here: http://ss64.com/bash/rsync_options.html


## Common useful settings
### Linux
```bash
rsync -acAXvPt "$sourceFolder" "$backupFolder"
```

### Windows (-> NTFS, FAT32 filesystems)
```bash
rsync -rlcvPt "$sourceFolder" "$backupFolder"
```


Add `$(date +%Y%m%d)` in path for **timestamp** (ex. `outputFile=/var/my-backup-$(date +%Y%m%d).tgz`)

