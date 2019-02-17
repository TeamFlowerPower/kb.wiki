
```bash
#!/bin/bash
#
#    setup a local python3 development environment without contamination of your global python3
#
#    in your python script you can now use as shebang line `#!./localDir/bin/python3` and everything works fine

venvdir="localDir"  # please modify

pyvenv "$venvdir"
. "$venvdir/bin/activate"
pip3 install --upgrade pip
pip3 install numpy  # and more
```