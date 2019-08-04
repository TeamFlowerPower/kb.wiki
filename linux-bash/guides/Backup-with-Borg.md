# Borg
Borg is a software for backup creation under linux, see [https://borgbackup.readthedocs.io](https://borgbackup.readthedocs.io). It uses deduplication and a similar "way" like git.

Separate bash scripts for each process as automatisation would make sense.

## Installation
```bash
sudo pacman -S borg
```

See also: [https://borgbackup.readthedocs.io/en/stable/installation.html](https://borgbackup.readthedocs.io/en/stable/installation.html).


## Usage
### Init a new backup repository with encryption enabled
```bash
borg init --encryption=<mode> /path/to/repo

# For remote repositories (via ssh)
borg init --encryption=<mode> user@hostname:/path/to/repo
# See: https://borgbackup.readthedocs.io/en/stable/quickstart.html#remote-repositories
```
Initialises a backup repository with a repository key - it will be asked for a key - and a path.

### Encryption modes

| Hash func | Auth-only args         | Encryption & auth mode (passphrase only) | Encryption & auth mode (passphrase + keyfile) |
| --------- | ---------------------- | ---------------------------------------- | --------------------------------------------- |
| SHA-256   | `authenticated`        | `repokey`                                | `keyfile`                                     |
| BLAKE2b   | `authenticated-blake2` | `repokey-blake2`                         | `keyfile-blake2`                              |

* To automate backups with passphrase set the `BORG_PASSPHRASE` env variable
* Keyfiles will be stored in `.config/borg/keys`
* Speed
    * Generally `BLAKE2b` is faster than `SHA-256` (Intel/AMD 64-bit CPUs)
    * `authenticated-blake2` is faster than `none` & `authenticated`
    * `--encryption` can be `none` (no passphrase, no keyfile) -> however `SHA-256` is used as chunk ID hash -> **not** the fastest option










### second step:

```bash
borg create /path/to/repo::'{hostname}-{now}' \
    /home/$user \
    --exclude '/home/*/.cache/*'    \
    --exclude "/home/$user/.xsession-errors" \
    --exclude-caches  \
    --compression lz4 \
    --progress \
    --one-file-system
```

to create a backup of the current user's home folder, change username and /path/to/repo to your needs.

Later its possible to list all created backups inside the repository via:
```bash
borg list /path/to/rep
```

For extraction you can use the following command:
```bash
borg extract /path/to/rep::backupNAME --progress
```
where backupNAME is the name of the backup that should be extracted.


