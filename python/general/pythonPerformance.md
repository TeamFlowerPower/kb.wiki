## Timing Framework
This is a helpful snippet in order to measure and compare different implementations.

```python3
import timeit
import pypiscout as sc
import datetime

FACTOR = 10**7+1

class aClass:
    def __init__(self):
        self.a = "a"
        self.b = "b"
        self.c = "c"
        self.d = "d"
        self.e = "e"
        self.f = "f"

anObj = aClass()


def function1ToMeasure():
    """
    YOUR CODE
    :return: None
    """
    pass


def function2ToMeasure():
    """
    YOUR CODE
    :return: None
    """
    pass


if __name__ == "__main__":
    sc.header("Let's do this!")

    timeStart_empty = timeit.default_timer()
    for i in range(0, FACTOR):
        pass
    timeEnd_empty = timeit.default_timer()
    sc.info("Job no load finished at:  {}  (duration: " "{:.12f} s)".format(datetime.datetime.now().strftime("%H:%M:%S"), (timeEnd_empty - timeStart_empty)))

    # ########################

    # Function 1
    timeStart = timeit.default_timer()
    for i in range(0, FACTOR):
        function1ToMeasure()
    timeEnd = timeit.default_timer()
    sc.info("Job 1 finished at:            {}  (duration: " "{:.12f} s)".format(datetime.datetime.now().strftime("%H:%M:%S"), (timeEnd - timeStart)))

    # Function 2
    timeStart = timeit.default_timer()
    for i in range(0, FACTOR):
        function1ToMeasure()
    timeEnd = timeit.default_timer()
    sc.info("Job 2 at:            {}  (duration: " "{:.12f} s)".format(datetime.datetime.now().strftime("%H:%M:%S"), (timeEnd - timeStart)))
```

## Tracing Tools
* `pyinstrument` (statistical profiler (polls every 1 ms the call stack))
* Pythons build-in `cProfile`
    * Visualisation possible with
        * [gprof2dot](https://github.com/TeamFlowerPower/kb/wiki/callGraphsUMLdiagrams#usage) as a call graph
        * [SnakeViz](https://jiffyclub.github.io/snakeviz/)

## Performance hints
### Loops
* List comprehensions are generally faster than ordinary for-loops

### Strings
#### Concatenation
F-strings are usually fastest (and (!) most readable).
See also: https://stackoverflow.com/a/38362140/4773274

### Additional Resources
* https://wiki.python.org/moin/PythonSpeed/PerformanceTips
* [Map, for, list comprehensions, disassembly](https://stackoverflow.com/questions/1247486/list-comprehension-vs-map)
* [Looping over Pandas DataFrames](https://towardsdatascience.com/how-to-make-your-pandas-loop-71-803-times-faster-805030df4f06)

## JIT
### Cython
Actually this is not really JIT since you compile before you run.

* [HowTo using setuptools | 1](https://blog.easyaspy.org/post/16/2019-05-15-compiling-python-code-with-cython)
* [HowTo using setuptools | 2](https://luminousmen.com/post/resolve-cython-and-numpy-dependencies)
* Set compiler via `python.exe setup.py build_ext --inplace --compiler=msvc` (Windows example with MSVC)


## Linux
### Process monitoring
```bash
top -p PID
```
-> However only live results (no history)

## Windows
### Windows Perfmon
* [MS Windows perfmon cmd line usage](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/perfmon)
* [Blog about perfmon](https://www.groovypost.com/howto/use-performance-monitor-on-windows-11/)

### Perf equivalents
https://stackoverflow.com/questions/34641644/is-there-a-windows-equivalent-of-the-linux-command-perf-stat

### Tracing
Windows performance toolkit and analyser: https://learn.microsoft.com/en-us/windows-hardware/test/wpt/