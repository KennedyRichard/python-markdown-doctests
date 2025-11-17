# Documentation/tests for the myoperations package

myoperations package: a collection of functions representing basic math operations.

The package was designed with only a few simple functions in order to demonstrate the power of Python doctests using markdown.



## Imports

Note that the doctests contain no import statements, since the needed objects are imported and fed to the namespace automatically in the sibling `testmarkdown.py` module (using the `globs` parameter of `doctest.DocFileSuite()`). Check the code and comments in that file to learn about the needed measures and optional decisions made regarding discovering and loading markdown doctests.

The imported objects are described in the following paragraphs.

For this test, we loaded the functions `add`, `subtract`, `multiply` and `divide` from our package. We also decided to load [operator.mul](https://docs.python.org/3/operator.html#operator.mul) and [operator.truediv](https://docs.python.org/3/library/operator.html#operator.truediv) from the standard library, just to compare the results with our own `multiply` and `divide` functions.

Since the `operator` module is in the standard library and is thus visible regardless of the location from where the Python interpreter sees the code, it could've been imported from within the doctests below as well (the lines beginning with `>>>`).


## Using the functions


### `add` function

Below we show the `add` function in action.

```python
>>> add(0, 0)
0
>>> add(1, 1)
2
>>> add(1, -1)
0

```

Note that the last line in code block containing tests, like the one above, is always empty. This is so because otherwise the three backticks used to indicate the end of a code block in markdown would be interpreted as output of the previous doctest.


### `subtract` function

Here we show the `subtract` function in action.

```python

>>> subtract(0, 0)
0
>>> subtract(1, 1)
0
>>> subtract(1, -1)
2

```

### `multiply` function

Below we not only demonstrate usage of the `multiply` function, but compare its results with `operator.mul` as well.

```python
>>> multiply(0, 1)
0
>>> multiply(1, 1)
1
>>> multiply(2, 1)
2
>>> multiply(2, -2)
-4
>>> multiply(-2, -2)
4

>>> multiply(1, 1) == mul(1, 1)
True
>>> multiply(2, -2) == mul(2, -2)
True

### because all lines which begin with >>> in this markdown file
### are executed as Python doctests, you can use comments as well,
### including doctests directives, like this one:

>>> multiply # doctest: +ELLIPSIS
<function multiply at 0x...>

```

### `divide` function

Below we demonstrate the `divide` function, also comparing its results with `operator.truediv`.

```python
>>> divide(1, 1)
1.0
>>> divide(1, 2)
0.5

>>> divide(3, 2) == truediv(3, 2)
True

>>> divide(1, 0)
Traceback (most recent call last):
...
ZeroDivisionError: division by zero

### could've also used another directive here to make it even simpler...
>>> divide(1, 0) # doctest: +IGNORE_EXCEPTION_DETAIL
Traceback (most recent call last):
ZeroDivisionError

```

## Conclusion

Although I didn't need to use other markdown features like tables, media (images, etc.), alerts/admonitions and more in this demonstration, I could've easily done so if I needed.

Depending on the service that will be hosting your repository, you could even be able to provide extra features. For instance, cool visualizations, like this [mermaid](https://mermaid.js.org/) diagram that will be properly rendered if you are reading this document on GitHub:

```mermaid
---
config:
  flowchart:
    htmlLabels: false
---
flowchart LR
    markdown["**myoperations** library"]
    newLines["add()
    subtract()
    multiply()
    divide()"]
    markdown --> newLines
```

On top of that, as could be seen throughout the document, other features like links were used, and if you are reading this document on GitHub, there's even a button somewhere in the interface to show a table of contents for this entire document, making it easier to navigate between specific subsections.

For all those reasons, markdown is a wonderful format for Python doctests. This is something that may be exclusive to the language, or at least, very rarely seen on other languages.

Of course, it all depends on your needs and purposes. The extra effort needed to write a whole document like this may not be worth it if your code is very simple.

But if your code is very versatile and there are many things it can do and you want to demonstrate those things in detail to your users in a instructional, structured, and perhaps visual way, then markdown doctests will provide many useful features for that, on top of still being plenty readable in plain text form, when it is not rendered.

You can also write your text as paragraphs instead of breaking the lines yourself like you'd do within a Python script/module. And the text is rendered in a font that is usually larger and more beautiful than the ones used in whichever environment/tool you are used to write your code, in addition to support extra formatting like bold text, etc.

As argued in the [article](https://kennedyrichard.com/articles/rich-expressive-python-doctests-markdown.md) that motivated the creation of this repository:

> Remember: your doctests don't need to demonstrate only the basic usage of your code, but instead you can also go further and unlock many possibilities in the minds of your users by taking the extra time and care to demonstrate such power with more detailed and visually pleasing tests with markdown.
>
> If you were to include all those additional tests inside your Python modules, in the docstrings of your definitions, the scripts could end up bloated and present a wall of text before a user could inspect the actual code in the body of the definitions. Python markdown doctests offer a much more friendly environment for exploration and learning, beautifully rendered, and offers the possibility of using visual elements to support/increment such learning.
