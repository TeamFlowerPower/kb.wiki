# Packaging for pip distribution

1. `pip3 install setuptools`
1. `pip3 install wheel` (for `bdist_wheel`)
1. `python setup.py sdist bdist_wheel`


* `sdist` creates a `.tar.gz` in `dist/`
* `bdist_wheel` (you need `pip3 install wheel` herefore) creates a `.whl` in `dist/`
* `bdist` creates a `.zip` in `dist/` (contains a full path structure with the relevant packages) **=> normally not needed**

See here for a lengthy documentation: https://packaging.python.org/tutorials/packaging-projects/


# Update all installed pip packages

Based on: [https://stackoverflow.com/a/3452888/4773274](https://stackoverflow.com/a/3452888/4773274)

Authors: [rbp](https://stackoverflow.com/users/158773/rbp), [Dukeling](https://stackoverflow.com/users/1711796/dukeling)


```bash
#!/bin/bash
pip3 freeze --local | grep -v '^\-e' | cut -d = -f 1  | xargs -n1 sudo pip3 install -U
```
