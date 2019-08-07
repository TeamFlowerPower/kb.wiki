

# Print files with prefixed line numbers
```bash
# Print files with prefixed line numbers
grep -n "." ./myFile.json
```

# ftsearch
Performs a full text search recursivly in current folder 

```bash
# Performs a full text search recursivly in current folder 
grep --color=auto -rnw '.' -e "$@"
```


# Easy table generation for markdown
Install [`csv2md`](https://github.com/mplewis/csvtomd): `pip3 install csv2md`.


1. Create your table via LibreOffice Calc or MS Excel, ...
2. Save it as `.csv`
3. Run `csv2md -d ';' filename` (`-d`: use `;` as delimiter)

# Explore disk usage
ncdu is a command line tool to explore the current disk usage:

```
ncdu -x .
```
(-x handles only local filesystem)