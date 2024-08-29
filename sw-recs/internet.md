# Internet
## Browser
### Google Chrome
### Memory consumption
Just some note about RAM; in my unscientific observations I saw that as a rule of thumb a Chrome tab consumes between 50 and 250 MB of RAM. On average 120-150 MB.

#### Enterprise policies
* Located in `Computer\HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Google\Chrome`
* Documentation: https://chromeenterprise.google/policies/
* Check currently applied policies [chrome://policy/](chrome://policy/)

## Browser extensions
* [**AdblockPlus**](https://chrome.google.com/webstore/detail/adblock-plus-free-ad-bloc/cfhdojbkjhnklbpkdaibdccddilifddb) - Stops ads.
    * See here how to add [custom rules](https://webapps.stackexchange.com/a/117541/259460) to **stop** appearing **"people also search for" in Google search**.
* [**SessionBuddy**](https://chrome.google.com/webstore/detail/session-buddy/edacconmaakjimmfgnblocblbcdcpbko) - Save sessions from Chrome; never loose your open tabs
* [**DJSON.**](https://chrome.google.com/webstore/detail/djson-json-viewer-formatt/chaeijjekipecdajnijdldjjipaegdjc?hl=en) - JSON Viewer, Formatter, Prettifier
* [**TabModifier**](https://chrome.google.com/webstore/detail/tab-modifier/hcbgadmbdkiilgpifjgcakjehmafcjai/related?hl=en) - Modify tab icons/title; parse/reorder titles/pages
* [**Redirector**](https://chrome.google.com/webstore/detail/redirector/ocgpenflpmgnfapjedencafcfakcekcd) - Changes URLs using RegEx patterns and wildcards; configs can be exported as JSON
* [**Multiple Search and Highlight**](https://chromewebstore.google.com/detail/doagleaopbffngpffnmnajoiablpakfj)(https://chromewebstore.google.com/detail/multiple-search-and-highl/doagleaopbffngpffnmnajoiablpakfj?hl=en) - Highlight multiple words, regex search, ...
    * Go to [chrome://extensions/shortcuts](chrome://extensions/shortcuts) and add a shortcut if needed
* [**Chrome Regex Search**](https://chrome.google.com/webstore/detail/chrome-regex-search/bpelaihoicobbkgmhcbikncnpacdbknn) - Use regular expressions to search on websites (not the best but others are worse)
* [**KeePassXC-Browser**](https://chrome.google.com/webstore/detail/keepassxc-browser/oboonakemofpalcgghocfoadofidjkkk) - Browser integration plugin for password manager

## Password manager
* [KeePassXC](https://keepassxc.org/)
    * Also available **without** cloud sync (for privacy reasons / potential risk of data leaks)
    * Multiple encryption options for password database
    * Very lightweight but feature rich
    * No install / portable version available (even supports auto-start)
    * Install the [Chrome extention](https://chrome.google.com/webstore/detail/keepassxc-browser/oboonakemofpalcgghocfoadofidjkkk?hl=en) for full support within the browser
