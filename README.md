# Selenium WebDriver · Python practice

Standalone scripts for learning browser automation with Python. Start with a browser launch, then explore how to locate page elements and control the viewport.

| Example | Topic |
| --- | --- |
| [FirstTest.py](FirstTest.py) | Open the Selenium website with WebDriver |
| [elements_locators_second.py](elements_locators_second.py) | Find elements on a page |
| [loginiii.py](loginiii.py) | Explore a login form |
| [browserCommandsIV.py](browserCommandsIV.py) | Browser commands |
| [viewportsV.py](viewportsV.py) | Window size and viewport changes |

## Run the first example

Install Python 3 and the browser selected in the script. The example needs internet access.

```bash
git clone https://github.com/HimanshuAhir23/selenium-python-practice.git
cd selenium-python-practice
python -m venv .venv
source .venv/bin/activate  # PowerShell: .venv\Scripts\Activate.ps1
python -m pip install selenium
python FirstTest.py
```

The scripts are individual demonstrations. External pages and their selectors may change. Use only test accounts on sites where you have permission to automate interactions.

For assertion and exception examples, see [pytest practice](https://github.com/HimanshuAhir23/Pytest_practice).
