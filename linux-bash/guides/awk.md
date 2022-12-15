# AWK
`awk` is a powerful *line-by-line* text processor.

There exists some flavours:

* AWK - original from AT&T
* NAWK - A newer, improved version from AT&T
* **GAWK** - GNU AWK (from the Free Software foundation)

This article will cover `gawk`.

**The [documentation from GNU Awk](https://www.gnu.org/software/gawk/manual/html_node/index.html) is really good!**

## General
### Basic syntax
```bash
pattern { action }
pattern { action }
pattern { action }
...
```


### Run script
Executing an `awk` file:

```bash
awk -f myScript.awk
```

## Interesting functions and applications
### Skip an uninteresting line
```bash
 awk '/^\/\// {next} // { print }' ./someFile.txt
```

### Print text aligned
Prints column 1 and 4 nicely separated by spaces ([the syntax](https://www.gnu.org/software/gawk/manual/html_node/Printf.html) is similar to C's `printf`):
```bash
awk '{ printf("%-40s%s\n", $1, $4) }'
```

### TODO
```bash
$ grep -R "CI_TYPE =" ../modules/* | grep -v dummy | awk 'match($1, /modules\/(.*)\/main\.tf/, ary) { $1 = ary[1]; gsub(/"/,"", $4); printf("%-40s %s %.5f\n", $1, $4, 5); }'
```
