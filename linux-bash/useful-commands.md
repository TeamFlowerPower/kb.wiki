# Content
1. [Content](#content)
2. [ddrescue](#ddrescue)
3. [Print files with prefixed line numbers with `grep`](#print-files-with-prefixed-line-numbers-with-grep)
4. [Full-text search](#full-text-search)
5. [Easy table generation for markdown](#easy-table-generation-for-markdown)
6. [Explore disk usage](#explore-disk-usage)
7. [diff's](#diffs)
8. [Find execute](#find-exec)
9. [Wacom Intuos Dual Monitor Config (Offset)](#wacom-dual-monitor-config)

------------------------

## ddrescue
Recover hard disks, scratched CDs, DVDs, ...

```bash
ddrescue -d -r 3 -b 2048 /dev/sr1 /media/sdd1/mystuff.iso /media/sdd1/mystuff.log
          ^    ^    ^^^^^^   ^      ^^^^^^^^^^^^^^^^^^^^^^  ^^^^^^^^^^^^^^^^^^^^^^^
          |    |       |     |       rescue file = output   log file (kind of index
    try 3 times before |  device                            of what is recovered)
    giving up          |  CD/DVD/..
          |            |
          |      Set block size 
          |      2048 = standard 
          |      for CD/DVD
          |  
          |
          |
-d: direct access to the drive without any caching
```


For more info: https://html5.litten.com/how-to-fix-recover-data-from-a-scratched-or-damaged-cd-or-dvd/


## Print files with prefixed line numbers with `grep`
```bash
# Print files with prefixed line numbers
grep -n "." ./myFile.json
```

## Full-text search
Performs a full text search recursivly in current folder 

```bash
# Performs a full text search recursivly in current folder 
grep --color=auto -rnw '.' -e "$@"
```


## Easy table generation for markdown
Install [`csv2md`](https://github.com/mplewis/csvtomd): `pip3 install csv2md`.


1. Create your table via LibreOffice Calc or MS Excel, ...
2. Save it as `.csv`
3. Run `csv2md -d ';' filename` (`-d`: use `;` as delimiter)


## Explore *disk usage*
ncdu is a command line tool to explore the current disk usage:

```
ncdu -x .
#    ^^ ^---------- path
#    ||
#  Handle only local filesystem

```


## diff's
Of course [Kdiff3](http://kdiff3.sourceforge.net/) and [Meld](https://meldmerge.org/) are great tools. When it comes to **huge amounts** of data and **speed** other tools might be more beneficial (note: in my case - diff'ing 2 x 1 TiB of data let Kdiff3 hang and Meld crash):

* `diff -qr dir1/ dir2/`
    * Reads both folders in parallel (Kdiff3 and Meld do sequential reads :-1: )
    * Good if you only want to see if a file differs
* `git diff --no-index --summary dir1/ dir2`
    * Good if you want to compare file **contents**
    * You can also just get a summary (`--summary` (just tells you if a file differs) or `--compact-summary` (additions/deletions style)) where you can hide the actual content diff's




## Find exec
Some examples with `find` execute:

### Replace invalid NTFS characters
Invalid characters
* https://docs.microsoft.com/en-us/windows/win32/intl/character-sets-used-in-file-names -> `\`, `/`, `.`, `?`, and `*`
* https://stackoverflow.com/a/31976060/4773274 -> `>`, `:`, `"`, `/`, `\`, `|`, `?` and `*`.

```bash
# Find all invalid file names
find ./  \( -iname "*:*" -o -iname "*|*" -o -iname "*\?*" -o -iname "*\**" \)
#       ^^^----------    ^^-- OR   ------^^---------------^^               ^^
#                   |----------- expressions -------------------------------
#                      (see: https://unix.stackexchange.com/a/50613/116710)

# Replacement example with perl-rename (for some distributions it's just `rename`)
find ./ -iname "*:*" -exec perl-rename -n 's/:/-/' {} \;
#                           dry-run ---^^  ^^^^^^----- perl substitute pattern
```
For perl substitute patterns see also https://perldoc.perl.org/perlre.html.

## Wacom Dual Monitor Config
Say your monitor is right to your other (main) display and you only want to use your graphics tablet on your right monitor:

```bash
#!/bin/bash
xsetwacom --set 20 MapToOutput "2560x1440+1920+0"
```
