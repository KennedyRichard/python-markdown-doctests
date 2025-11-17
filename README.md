
# Python markdown doctests

Demonstration of Python doctests with markdown for featureful beautiful documentation targeted at exploration and learning.

Made by me, [Kennedy](https://kennedyrichard.com), born in 1990.

As explained in [this article](https://kennedyrichard.com/articles/rich-expressive-python-doctests-markdown.md), markdown is an excellent format for doctests because it provides features such as rich text, structure via headings, additional formats like tables, images and other media. It is also supported by GitHub and many other services.

This repository was created as a counterpart to such article, in order to demonstrate markdown's usage and capabilities as Python doctests. It contains a simple Python package with a doctest written as a markdown file.

We use Python's [unittest](https://docs.python.org/3/library/unittest.html) module to automatically discover and execute doctests.

To discover and execute the markdown docstests in this repository (there is one such file in this repository), simply execute teh command below from within the top-level directory in this repository (the one where you can see the `myoperations` folder when you list its contents):

```
python3 -m unittest
```

To see how the code and test are written/organized, look into the `mypackage` folder and its contents.

More importantly, the `mypackage/tests/myoperations.test.md` file is the markdown doctest itself, the featureful documentation we aim to demonstrate in this repository. Check it to see the advantages of markdown doctests for yourself and decide whether your projects (or at least some of them) can benefit from them.

As an exercise, you can try modifying the tests so they fail on purpose, so that you can see how detailed the generated error messages are, and how Python markdown doctests work like any other doctests while offering a lot more features, better presentation and many additional elements to assist in learning/exploration.
