# Creating call graphs

![Call graph](https://www.sharcnet.ca/help/images/8/84/Gprof_plot.png "Call graph result")

## Installation

```bash
sudo apt-get install graphviz
pip3 install gprof2dot
```

## Usage
Generate data using python3

```bash
python3 -m cProfile -o test.profile ./MAdZ.py
#                       ^^^^^^^       ^^^^^
#                     output file   input file (to be analysed)
```

Generate a `.dot` file from profiled data:

```bash
gprof2dot -f pstats test.profile -o callingGrpah.dot
```

Generate a `.png` with 300 dpi resolution (default = 96dpi) from our `.dot`-file using graphviz:

```bash
dot -Tpng -Gdpi=300 callingGrpah.dot > callingGrpah.png
```

We also want a `.svg`:

```bash
dot -Tsvg callingGrpah.dot > callingGrpah.svg
```
# Creating UML class diagrams
## Installation
```bash
pip3 install pylint                 # pyreverse is part of the pylint package
sudo apt install graphviz           # Needed for visualisation
```
## Usage
```
pyreverse -ASmy -o png ./MAdZ.py -p MAdZ
#               ^^^^^    ^^^^^^    ^^^^
#        output format    |||       output filename ("classes" will be prepended)
#                    file to analyse
```

See also https://www.logilab.org/blogentry/6883