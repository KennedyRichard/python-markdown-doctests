
### standard library imports

from pathlib import Path

from doctest import DocFileSuite

from operator import mul, truediv


### local imports
from ..myoperations import add, subtract, multiply, divide



### this directory
THIS_DIR = Path(__file__).parent


### a function called "load_tests" is a Python module whose name starts
### with "test" is automatically discovered by the unittest module
### when it is executed with the "python3 -m unittest" command in the
### top-level folder of the repository
###
### it is then executed to load tests/doctests
###
### in this particular application, we use it to include the doctests
### from the .test.md, along with all the imported objects need in the
### namespace where these tests execute
###
### note that using the .test.md extension is optional, you can simply
### use `.md`;
###
### I use .test.md instead to differentiate those files from other .md
### files that may be present occasionally, like a README.md;
###
### another possibility would be to only use md files whose names ended
### or started with "test";
###
### you need a .py file like this because unittest will only look for
### tests in .py files;

def load_tests(loader, tests, ignore):
    """Loads and setup tests to be executed by the unittest module.

    The name must be load_tests, so the unittest module knows it is
    supposed to be used to grab additional tests.
    """

    test_md_files = [
        str(item.relative_to(THIS_DIR))
        for item in THIS_DIR.iterdir()
        if ''.join(item.suffixes) == '.test.md'
    ]

    if test_md_files:

        tests.addTests(

            ## test suite
            DocFileSuite(

                ## test files to include
                *test_md_files,

                ## names to include in the namespace of each test

                globs={
                    'add': add,
                    'subtract': subtract,
                    'multiply': multiply,
                    'divide': divide,

                    'mul': mul,
                    'truediv': truediv,
                },
            )
        )

    return tests

