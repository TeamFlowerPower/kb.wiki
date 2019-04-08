This page is *no* legal advise.

# FOSS (Free and Open Source Software) notes

## Interesting Licences
* [CC0](https://creativecommons.org/share-your-work/public-domain/cc0/)
    * [Suitable for software](https://wiki.creativecommons.org/wiki/CC0_FAQ#May_I_apply_CC0_to_computer_software.3F_If_so.2C_is_there_a_recommended_implementation.3F)
* [GPL v3](https://www.gnu.org/licenses/gpl-3.0.en.html)
* MIT
* Apache v2
    * Requires a NOTICE file
* MPL v2
    * good tradeoff between Apache and GPL v3
* BSD 3-clause (aka Modified BSD licence)
* Creative Commons (all kinds)
    * Documentation purposes


## Compare Licences

* [GNU GPL compability of several FOSS licences](https://www.gnu.org/licenses/license-list.html#SoftwareLicenses); contains short explanations about important points of those
* [Quick non-legal overview](https://tldrlegal.com/)
* [Licences by category](https://opensource.org/licenses/category) (open source initiative)
* [Table overview](https://choosealicense.com/appendix/)
* [Overview on Wikibooks](https://en.wikibooks.org/wiki/FOSS_Licensing/How_to_Make_the_Source_Free_or_Open)
* [MIT, Apache, BSD 3-clause compared](https://snyk.io/blog/mit-apache-bsd-fairest-of-them-all/)

## Public domain
Public domain is not accepted in all countries. Consider [CC0](https://creativecommons.org/share-your-work/public-domain/cc0/) instead

## Code boilerplate
In some licences this is required.

If *not* it is good practice to include a short header in each file stating:

* Autor name(s) + email address
* Licence: full name + link


## Copying from Stack Overflow

User content is licenced unter a [CC-BY-SA](https://creativecommons.org/licenses/by-sa/2.0/) licence.

Excerpt from the above link:

> If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original.

Some articles:
* ["What is the license status of StackOverflow code snippets?"](https://legalict.com/2016/01/07/what-is-the-license-status-of-stackoverflow-code-snippets/)
* [SO Terms of Service](https://stackoverflow.com/legal/terms-of-service/public)

## Attribution

## CC best practices
[Best practices for attribution of CC licenced content](https://wiki.creativecommons.org/wiki/best_practices_for_attribution)

### Examples - inline

```python
"""
MIT License toHumanReadable
Copyright (c) 2019 Marcel Schmalzl, Steve Göring
https://github.com/TeamFlowerPower/kb/wiki/humanReadable
"""
```

## CLAs
This topic worth endless discussions. Mostly a good tradeoff is to use a [DCO (Developer Certificate of Origin
)](https://developercertificate.org/). For the [Linux Kernel development](https://elinux.org/Developer_Certificate_Of_Origin) it is in use since ages ([example commit](https://github.com/torvalds/linux/commit/3a74987b24279d242d17f522f8435f1942a3c948)).

* [CLA Problems described by Richard Fontana](https://opensource.com/article/19/2/cla-problems)
    * "Richard is Senior Commercial Counsel on the Products and Technologies team in Red Hat's legal department. Most of his work focuses on open source-related legal issues."
