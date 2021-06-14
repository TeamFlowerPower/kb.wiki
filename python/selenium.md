# Short introduction to selenium
You can:
* execute .js commands, ...
* interact with websites,
* ...

**Selenium is availible in lots of different programming languages - not only python.**

# Installation
## Install selenium
```bash
pip3 install selenium
```

## Set up drivers
Then you normally need download a driver for your desired browser:
~~URL: http://www.seleniumhq.org/download/ refer to **Third Party Drivers, Bindings, and Plugins**~~

URL: https://www.selenium.dev/downloads/ go to **Platforms Supported by Selenium**

Direct links:
* Chromium: https://sites.google.com/chromium.org/driver/
* Firefox/Gecko: https://github.com/mozilla/geckodriver/releases

Then copy the files to the right place & adapt permissions.


### Example for the geckodriver (Firefox):
#### Ubuntu
```bash
sudo mv geckodriver /usr/bin/
chmod a+x /usr/bin/geckodriver
```

#### Windows
Just add your executable of the Gecko driver to your `Path` variables. For example:

```bash
# local (per `cmd.exe` session)
set PATH=%PATH%;C:\Users\usr\AppData\Local\Programs\geckoDriver

# global
setx PATH C:\Users\usr\AppData\Local\Programs\geckoDriver /m

# Or just add path via GUI
```

If path is not set correctly you probably get an error message like `Exception AttributeError: "'Service' object has no attribute 'process'" in <bound method Service.__del__ of <selenium.webdriver.firefox.service.Service object at 0x1006890d0>> ignored`

**Now we are ready to go! :D**


# Usage
## Basic example

```python3
from selenium import webdriver
from pyvirtualdisplay import Display               # not necessarily needed

display = Display(visible=0, size=(800, 600))      # not necessarily needed
display.start()                                    # not necessarily needed

driver = webdriver.Chrome()
driver.get("https://github.com/TeamFlowerPower")
print driver.page_source.encode('utf-8')
driver.quit()
display.stop()
```

Note: `quit()` may raise a warning/exception in Firefox; there is also `close()` where this message does not show up using Firefox but it does not close the window either.

## Do cool .js stuff
```python3
browser.execute_script("document.getElementById('email').setAttribute('value', 'recipient@gmail.com')");
```

# Additional Resources
* [Selenium doc as pdf](https://media.readthedocs.org/pdf/selenium-python/latest/selenium-python.pdf)