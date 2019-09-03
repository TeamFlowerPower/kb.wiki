# Travis Jobs
There are two types of configs

* Matrices and
* stages.

Matrices you would use to easily mix and match several settings. **You want to test (nearly) all of them.** Matrix projects run in parallel.

Using [stages](https://docs.travis-ci.com/user/build-stages/) you generally want a specific order. Stage projects run sequentially and parallel within a stage (-> aka [matrix expansion](https://docs.travis-ci.com/user/build-stages/matrix-expansion/) or via [multiple stages having the same name](https://docs.travis-ci.com/user/build-stages/warm-cache/)).


[Matrix expansion per stage](https://github.com/travis-ci/travis-ci/issues/8295) will hopefully integrated soon.

# YAML Spec
Travis uses YAML 1.1. See [here for the full specification](https://yaml.org/spec/1.1/)


# Travis CLI
Not on Windows users: I never managed to get that working on Windows (like encrypting a password for deployment). Just use a Linux virtual machine.


# A complex Travis config

* [Ruby Travis Config](https://github.com/ruby/ruby/blob/trunk/.travis.yml#L269)
    * Here you also see some aliases which are very handy if you have specific (and many) system configs but you do not want to run each for each stage

# Travis job debugging
-> https://docs.travis-ci.com/user/running-build-in-debug-mode/