# Help make this better

The most useful thing you can send is **a mistake the guide didn't catch.** Open an issue and say:

1. What the report said.
2. What was true.
3. How the AI got there, if you know.

Leave out names, websites and anything else that could identify a business, unless it's yours.

Also welcome: a business type that didn't fit, a source that has changed, and how long a report took you, with the AI you used.

For changes to files: edit the file, run `python3 tests/stamp.py` if it's in `docs/`, then run `python3 -m unittest discover -s tests`. **Keep every guide file under 6,000 characters:** in our Grok test, its page reader cut four of the longer files at about 7,000 to 7,700 without saying so. The tests check this.

<!-- END OF FILE: CONTRIBUTING.md -->
