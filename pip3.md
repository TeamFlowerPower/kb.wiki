# Packaging for pip distribution

See here: https://packaging.python.org/tutorials/packaging-projects/


# Update all installed pip packages

Based on: [https://stackoverflow.com/a/3452888/4773274](https://stackoverflow.com/a/3452888/4773274)

Authors: [rbp](https://stackoverflow.com/users/158773/rbp), [Dukeling](https://stackoverflow.com/users/1711796/dukeling)


```bash
#!/bin/bash
pip3 freeze --local | grep -v '^\-e' | cut -d = -f 1  | xargs -n1 sudo pip3 install -U
```
