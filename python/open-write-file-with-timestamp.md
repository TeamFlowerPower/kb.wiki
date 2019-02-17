
Creates for outputs like: `prefix--2017-04-20_-_17h35m11_-_alphabeticallySorted.csv`

```python3
import datetime
import csv

prefix = "prefix"
postfix = "alphabeticallySorted"
currentDateTime = datetime.datetime.now().strftime("%Y-%m-%d_-_%Hh%Mm%S")

with open("./" + prefix + "-" + "-" + currentDateTime + "_-_" + postfix + ".csv", "w") as fp:
    # creates f.e.x.: `prefix--2017-04-20_-_17h35m11_-_alphabeticallySorted.csv`
    # do something
    pass
```
