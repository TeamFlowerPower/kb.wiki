
```python3
def toHumanReadable(num, suffix='B'):
    """
    Converts a number into a human readable format: humanReadableSize(168963795964) -> '157.4 GiB'
    Note: we use binary prefixes (-> 1kiB = 1024 Byte)
    :param num: Number to convert
    :param suffix: The suffix that will be added to the quantifier
    :return: Formatted string
    """
    count = 0
    bit_10 = 10
    num_tmp = num
    for prefix in UNIT_PREFIXES:
        if num_tmp > 1024:
            num_tmp = num_tmp >> bit_10
            count += 1
        else:
            return "{: .2f} {}{}".format(num/2**(count*bit_10), prefix, suffix)
```
