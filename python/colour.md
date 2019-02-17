# Coloured std::out in python3
These examples are heavily based on [SCout](https://github.com/holzkohlengrill/SCout) python library ([MIT licenced; Copyright (c) 2017, 2018 Marcel Schmalzl](https://github.com/holzkohlengrill/SCout/blob/master/LICENSE)).


## Check for colour support

```python3
Check whether std::out can use colour (optional)

    ::python3
    import sys

    def _canUseColour():
        """
        Checks if coloured text output is supported
        :return: True if colours are supported, otherwise False
        """
        supportedPlatforms = ["linux", "cygwin", "darwin"]
        platformSupported = False

        for platform in supportedPlatforms:
            if sys.platform.startswith(platform):
                platformSupported = True
                break

        isTty = hasattr(sys.stdout, 'isatty') and not sys.stdout.isatty()
        if platformSupported or isTty:
            return True
        else:
            return False
```


## Colour definitions

```python3
Some colour definitions

    ::pytyon3
    class Colours:
        """
        Colour definitions
        """
        WHITE = '\033[37m'          # Indeed very light grey
        BLUE = '\033[94m'
        GREEN = '\033[92m'
        WARNING = '\033[93m'        # Yellow
        ERROR = '\033[91m'          # Light red
        HEADER = '\033[1m'          # Bold white
        UNDERLINE = '\033[4m'
```

       
# Use the above functions for coloured std::out

```python3
colour = ""
stdColour = ""
if _canUseColour():
    colour = Colours.WARNING
    stdColour = Colours.WHITE
textOut = " ".join([colour + text + stdColour])
print(textOut)
```
